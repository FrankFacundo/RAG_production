# Using a slim version for a smaller base image
# FROM python:3.11.6-slim-bullseye@sha256:0c1fbb294096d842ad795ee232d783cab436c90b034210fe894f2bb2f2be7626
FROM python:3.11-slim-bookworm

RUN apt-get clean && apt-get update && apt-get install -y \
    poppler-utils \
    tesseract-ocr \
    ffmpeg \
    libsm6 \ 
    libxext6 

RUN rm -rf /var/lib/apt/lists/* && apt-get clean

WORKDIR /app

COPY . .

# Upgrade pip
RUN pip install --upgrade pip

# Increase timeout to wait for the new installation
# RUN pip install --no-cache-dir -r requirements.txt --timeout 20000
RUN pip install -r requirements.txt
RUN pip install .

RUN pip install debugpy

EXPOSE 40001

CMD ["uvicorn", "ai_rag.main:app", "--reload", "--host", "0.0.0.0", "--port", "40001"]
