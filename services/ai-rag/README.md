```bash
docker build -t ai-rag .
```

```bash
uvicorn ai_rag.main:app --host 0.0.0.0 --port 40001
```

```bash
docker run --rm \
--name ai-rag \
--mount type=bind,source="/home/frank/Code/multumbabel/services/ai-rag/ai_rag",target=/app/ai_rag \
--mount type=bind,source="/home/frank/datalake/models/embeddings",target=/app/models/embeddings \
--mount type=bind,source="/home/frank/datalake/docs",target=/app/docs \
-p 40001:40001 -p 5678:5678 ai-rag
```

```bash
curl -X GET "localhost:40001/"
```

```bash
curl -X GET "http://localhost:40001/update_database"
```

```bash
curl -X GET "http://localhost:40001/get_ids"
```

```bash
curl -X POST "http://localhost:40001/get_relevant_context" \
  -d '{"prompt": "qu est-ce que c est une directive du préprocesseur"}' \
  -H "Content-Type: application/json"
```

```bash
curl -X POST "http://localhost:30209/generate" \
  -d '{"prompt": "Hello world", "stream": false, "max_tokens": 4096}' \
  -H "Content-Type: application/json"
```
