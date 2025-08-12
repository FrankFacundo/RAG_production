# AI Postgres

docker build -t ai-postgres .

docker run --name ai-postgres -p 5433:5432 ai-postgres

psql -h localhost -p 5432 -U postgres -d ai_db

## Common psql commands

`SELECT * FROM user;`

---

docker build -t pgvector .
docker run --rm files ls -alh /files
docker tag pgvector frankfacundo/pgvector

# docker login -u frankfacundo

docker push frankfacundo/pgvector
