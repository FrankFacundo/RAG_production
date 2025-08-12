# Utils commands for CI

List images:

```bash
gcloud container images list --project trainingdev1
```

List images tags:

```bash
gcloud container images list-tags gcr.io/trainingdev1/ai-frontend --limit=999999 --sort-by=TIMESTAMP
```
