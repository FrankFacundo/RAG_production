#! /usr/bin/env bash

set -e
set -x

cd ../services/ai-backend-py
python -c "import ai_backend.main; import json; print(json.dumps(ai_backend.main.app.openapi()))" > ../../openapi.json
cd ../..
mv openapi.json services/ai-frontend-rag/
cd services/ai-frontend-rag
npm run generate-client
npx biome format --write ./client
