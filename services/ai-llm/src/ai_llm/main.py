import argparse
import json
import os
from typing import AsyncGenerator, AsyncIterator

import uvicorn
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse, Response, StreamingResponse
from vllm.engine.arg_utils import AsyncEngineArgs
from vllm.engine.async_llm_engine import AsyncLLMEngine
from vllm.outputs import RequestOutput
from vllm.sampling_params import SamplingParams
from vllm.utils import random_uuid

from ai_llm.constants import GPU_MEMORY_UTILIZATION, MAX_MODEL_LEN, MODEL_TYPE
from ai_llm.llm.configs.config import get_config
from ai_llm.logger_config import logger

API_KEY = os.getenv("AI__API_KEY")
PORT_DOCKER_LLM = os.getenv("PORT_DOCKER_LLM")
TIMEOUT_KEEP_ALIVE = 5
BENCHMARK = True

app = FastAPI(title="LLM Service", description="AI LLM Service")
engine = None


@app.get("/")
def health_check():
    logger.info("'/' endpoint was called")
    return Response(content="OK", status_code=200)


def verify_token(req: Request):
    token = req.headers.get("Authorization")
    if token != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return True


@app.post("/generate")
async def generate(
    request: Request, authorized: bool = Depends(verify_token)
) -> Response:
    try:
        request_dict = await request.json()
    except ValueError:
        logger.info("Decoding JSON has failed")
        raise HTTPException(
            status_code=400, detail="Bad request. Incorrect body syntax."
        )

    prompt = request_dict.pop("prompt")
    stream = request_dict.pop("stream", False)
    request_id = random_uuid()
    sampling_params = SamplingParams(**request_dict)

    results_generator: AsyncIterator[RequestOutput] = engine.generate(
        prompt, sampling_params, request_id
    )

    # Streaming case
    async def stream_results() -> AsyncGenerator[bytes, None]:
        async for request_output in results_generator:
            text_outputs = [output.text for output in request_output.outputs]
            ret = {"text": text_outputs}
            yield (json.dumps(ret) + "\0").encode("utf-8")

    if stream:
        return StreamingResponse(stream_results())

    # Non-streaming case
    final_output = None
    async for request_output in results_generator:
        if await request.is_disconnected():
            await engine.abort(request_id)
            print("\nrequest_output: ", request_output)
            return Response(status_code=499)
        final_output = request_output

    assert final_output is not None
    prompt = final_output.prompt
    if BENCHMARK:
        only_response = [output.text for output in final_output.outputs]
        if len(only_response[0]) == 0:
            raise HTTPException(status_code=400, detail="No more VRAM space.")
    text_outputs = [prompt + output.text for output in final_output.outputs]
    ret = {"text": text_outputs}
    return JSONResponse(ret)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", type=str, default=None)
    parser.add_argument("--port", type=int, default=30209)
    parser.add_argument("--ssl-keyfile", type=str, default=None)
    parser.add_argument("--ssl-certificate", type=str, default=None)

    parser.add_argument(
        "--root-path",
        type=str,
        default=None,
        help="FastPI root_path when app is behind a path based routing proxy",
    )

    parser = AsyncEngineArgs.add_cli_args(parser)
    args = parser.parse_args()
    engine_args = AsyncEngineArgs.from_cli_args(args)

    model_config = get_config(MODEL_TYPE)
    engine_args.model = model_config.model_path
    engine_args.tokenizer = engine_args.model
    engine_args.gpu_memory_utilization = GPU_MEMORY_UTILIZATION
    engine_args.max_model_len = MAX_MODEL_LEN
    engine_args.enforce_eager = True
    engine_args.tensor_parallel_size = 1

    engine = AsyncLLMEngine.from_engine_args(engine_args)

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=30209,
        log_level="debug",
        timeout_keep_alive=TIMEOUT_KEEP_ALIVE,
    )
