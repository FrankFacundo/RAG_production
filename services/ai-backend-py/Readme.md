# Backend Py

## Build

```bash
docker build -t ${SERVICE_BACKEND_PY}
```

## Run

```bash
docker run -it \
--env-file .env \
--mount type=bind,source="./ai_backend",target=/app/ai_backend \
-p ${PORT_BACKEND_PY}:${PORT_BACKEND_PY} ${SERVICE_BACKEND_PY} \
uvicorn ai_backend.main:app --host 0.0.0.0 --port ${PORT_BACKEND_PY} --reload
```

## Test

### API is up

```bash
curl -X GET "http://localhost:25001/"
```

### Test login

```bash
curl -X POST "http://localhost:25001/login/access-token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     --data-raw "username=test%2Badmin@bridge-data.com&password=pw_admin"
```

```bash
curl 'http://localhost:25001/login/access-token' \
  -H 'Content-Type: multipart/form-data; boundary=42' \
  --data-raw $'--42\r\nContent-Disposition: form-data; name="username"\r\n\r\ntest+admin@bridge-data.com\r\n--42\r\nContent-Disposition: form-data; name="password"\r\n\r\npw_admin\r\n--42--\r\n'
```

```bash
curl -X GET 'http://localhost:25001/login/test-token' \
     -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3MzY4MDUyNzIsInN1YiI6Ijk3MGQ0MTgxLTk1MDYtNDRmZS1iYTUzLTM2YTZmZmZhMjQ0YyJ9.oiGzB5ZMWPv9OO_gaLVehF4OGTl35ivVxsM0X0LaueA"
```

### Predict streaming

```bash
curl -X POST "http://localhost:25001/generate" \
     -d '{"prompt": "who are you", "user_id": "970d4181-9506-44fe-ba53-36a6fffa244c"}' \
     -H "Content-Type: application/json"
```

```bash
curl -X POST "http://localhost:25001/generate" \
     -d '{"prompt": "who are you", "user_id": "970d4181-9506-44fe-ba53-36a6fffa244c"}' \
     -H "Authorization: ${AI__API_KEY}" \
     -H "Content-Type: application/json" --output -
```

### Get relevant context

```bash
curl -X GET "http://localhost:25001/get_relevant_context" \
     -H "Authorization: ${AI__API_KEY}" \
     -H "Content-Type: application/json"
```

### Get documents structure

```bash
curl -X GET "http://localhost:25001/get_documents_metadata" \
     -H "Authorization: ${AI__API_KEY}" \
     -H "Content-Type: application/json"
```

### Download file from docs

```bash
curl -X GET "http://localhost:25001/download/test.pdf" \
     -H "Authorization: ${AI__API_KEY}" \
     -H "Content-Type: application/json"
```

### Update database

```bash
curl -X GET "http://localhost:25001/update_database" \
     -H "Authorization: ${AI__API_KEY}" \
     -H "Content-Type: application/json"
```

## To execute without Dockerfile

```bash
uvicorn app.main:app --host 0.0.0.0 --port 25001
```

## Open a terminal to debug

```bash
docker exec -it ${SERVICE_BACKEND_PY} /bin/sh
```

## Seed

```bash
source env.sh
./entrypoint seed
```
