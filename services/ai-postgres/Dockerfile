FROM postgres:16.1-bullseye

# Switch to root to install packages
USER root

# Install prerequisites for adding PGDG repository and pgvector itself
# lsb-release is needed for $(lsb_release -cs)
# curl or wget for fetching keys/packages
# gnupg for key management
# ca-certificates for https
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gnupg \
    lsb-release \
    ca-certificates

# Add PGDG APT repository
# 1. Import PGDG signing key
RUN curl -fsSL https://www.postgresql.org/media/keys/ACCC4CF8.asc | gpg --dearmor -o /usr/share/keyrings/postgresql-archive-keyring.gpg
# 2. Create the repository configuration file
RUN echo "deb [signed-by=/usr/share/keyrings/postgresql-archive-keyring.gpg] http://apt.postgresql.org/pub/repos/apt $(lsb_release -cs)-pgdg main" > /etc/apt/sources.list.d/pgdg.list

# Update package lists again after adding the new repository
RUN apt-get update

# Install pgvector for PostgreSQL 16
# The package name is typically postgresql-<version>-pgvector
RUN apt-get install -y --no-install-recommends postgresql-16-pgvector

# Clean up APT cache to reduce image size
RUN apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Switch back to postgres user (good practice, though entrypoint likely does this)
USER postgres

# Original environment variables
ENV POSTGRES_USER postgres
ENV POSTGRES_PASSWORD postgres
ENV POSTGRES_DB ai_db

# Copy init script - this script should now also enable the extension
COPY init.sql /docker-entrypoint.initdb.d/

EXPOSE 5432

# CMD ["postgres"] # This is inherited from the base image