FROM docker:git

RUN apk update \
    && apk add bash ca-certificates curl python3 \
    && update-ca-certificates \
    && cd /opt \
    && curl https://sdk.cloud.google.com > install.sh \
    && bash install.sh --disable-prompts --install-dir=/opt \
    && ln -s /opt/google-cloud-sdk/bin/gcloud /usr/bin/gcloud \
    && rm -f install.sh \
    && apk add --update libintl \
    && apk add --virtual build_deps gettext \
    && cp /usr/bin/envsubst /usr/local/bin/envsubst \
    && apk del build_deps \
    && rm -rf /var/cache/apk/* \
    && echo "y" | gcloud components install kubectl \
    && ln -s /opt/google-cloud-sdk/bin/kubectl /usr/bin/kubectl
