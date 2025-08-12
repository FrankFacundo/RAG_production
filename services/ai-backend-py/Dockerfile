FROM python:3.11.6-slim-bullseye

# Install dependencies
WORKDIR /app
ADD requirements.txt /app/requirements.txt
RUN pip install -r requirements.txt

# Putting out app code
ADD ai_backend /app/ai_backend
ADD pyproject.toml /app/pyproject.toml
ADD LICENSE.txt /app/LICENSE.txt
RUN pip install .


# CMD ["uvicorn", "ai_backend.main:app", "--host", "0.0.0.0", "--port", "25001", "--workers", "2"]
CMD ["uvicorn", "ai_backend.main:app", "--host", "0.0.0.0", "--port", "25001"]
EXPOSE 25001
