FROM python:3.9

# ADD pip.conf /pip.conf
# ENV PIP_CONFIG_FILE=/pip.conf

WORKDIR /app
ADD src /app/src
ADD pyproject.toml /app/pyproject.toml
ADD LICENSE.txt /app/LICENSE.txt

ADD requirements.txt /app/requirements.txt
RUN pip install -r requirements.txt
RUN pip install -e .

CMD ["python", "ai_llm/main.py"]
EXPOSE 30101
