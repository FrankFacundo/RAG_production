# Develop

Build:

```bash
docker build -t ai-llm .
```

Run in cloud:

Remote terminal:

```bash
ssh root@213.181.110.225 -p 30121 -i ~/.ssh/id_ed25519

/usr/local/lib/python3.10/dist-packages/vllm/core/

watch -n 0.1 "nvidia-smi"
pip install --ignore-installed locust

```

```bash
scp -P 15440 -r /home/frank/Code/multumbabel/services/ai-llm root@38.128.233.202:/workspace
```

```bash
cd /workspace/ai-llm
pip install -r requirements.txt
pip install --ignore-installed locust
pip install -e .
cd /workspace/ai-llm/test/locust
rm /usr/local/lib/python3.10/dist-packages/vllm/core/scheduler.py
cp scheduler.py /usr/local/lib/python3.10/dist-packages/vllm/core
chmod +x entrypoint.sh
```

```bash
cd /workspace/ai-llm
python src/ai_llm/main.py
```

```bash
cd /workspace/ai-llm/test/locust
./entrypoint.sh cli
```

```bash
cat /usr/local/lib/python3.10/dist-packages/vllm/core/scheduler.py
cat /workspace/ai-llm/src/ai_llm/main.py
```

Run in development mode:

```bash
pip install -r requirements.txt
pip install -e .
python src/ai_llm/main.py
```

```bash
docker run --rm --runtime=nvidia --gpus all \
--name ai-llm \
--mount type=bind,source="./src",target=/app/src \
-p 30209:30209 ai-llm
```

```bash
docker run --rm \
--name ai-llm \
--mount type=bind,source="./src",target=/app/src \
-p 30209:30209 ai-llm
```

Test:

```bash
curl -X GET "http://localhost:30209/"
```

```bash
curl -X POST "http://localhost:30209/generate" \
  -d '{"prompt": "Hello world", "stream": false, "max_tokens": 4096}' \
  -H "Content-Type: application/json"
```
