#!/bin/bash
set -e

function runSeed {
    python ai_backend/seed/seed.py
}

function convert_dotenv {
  # Input and output file names
  INPUT_FILE=".env"
  OUTPUT_FILE="env.sh"

  # Check if the input file exists
  if [ ! -f "$INPUT_FILE" ]; then
    echo "Error: $INPUT_FILE not found!"
    exit 1
  fi

  # Create or overwrite the output file
  echo "#!/bin/bash" > "$OUTPUT_FILE"

  # Read the .env file line by line
  while IFS= read -r line || [ -n "$line" ]; do
    # Skip empty lines and lines starting with a comment (#)
    if [[ -z "$line" || "$line" =~ ^# ]]; then
      continue
    fi

    # Add the "export" keyword and write to the output file
    echo "export $line" >> "$OUTPUT_FILE"
  done < "$INPUT_FILE"

  # Make the output file executable
  chmod +x "$OUTPUT_FILE"

  echo "$OUTPUT_FILE created successfully."

}

if [[ "$1" == 'dev' ]]; then

  # uvicorn ai_backend.main:app --host 0.0.0.0 --port 25001
  python ai_backend/main.py

fi

if [[ "$1" == 'docker' ]]; then

  docker rm ${SERVICE_BACKEND_PY}

  docker run -it \
  --env-file .env \
  --mount type=bind,source="./ai_backend",target=/app/ai_backend \
  -p ${PORT_BACKEND_PY}:${PORT_BACKEND_PY} ${SERVICE_BACKEND_PY} \
  uvicorn ai_backend.main:app --host 0.0.0.0 --port ${PORT_BACKEND_PY} --reload

fi

if [[ "$1" == 'seed' ]]; then

  convert_dotenv
  source env.sh
  runSeed

fi
