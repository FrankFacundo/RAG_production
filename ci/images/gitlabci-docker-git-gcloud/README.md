# gitlabci-docker-git-gcloud

This Docker is inspired by: https://github.com/marcuswelz/gitlabci-docker-git-gcloud

It has been changed in order to update kubectl (error: `Error from server (NotFound): the server could not find the requested resource`).

```
GITLAB_ACCOUNT=frank.facundo
GITLAB_REPOSITORY=multumbabel
cd $AI_PATH/ci/images/gitlabci-docker-git-gcloud
docker build -t gitlabci-docker-git-gcloud .
docker login registry.gitlab.com
docker tag gitlabci-docker-git-gcloud registry.gitlab.com/$GITLAB_ACCOUNT/$GITLAB_REPOSITORY/gitlabci-docker-git-gcloud:latest
docker push registry.gitlab.com/$GITLAB_ACCOUNT/$GITLAB_REPOSITORY/gitlabci-docker-git-gcloud:latest
```
