"""
Test QDRANT API
curl \
    -X GET 'https://806ad74a-392a-4687-974e-c96c6f91e834.us-east4-0.gcp.cloud.qdrant.io:6333' \
    --header 'api-key: API_KEY'
"""


from ai_backend.modules.vdb.base import VBD


class QdrantVDB(VBD):
    def __init__(self):
        pass

    def ingest(self):
        print("Ingesting")
        # Perform API call or actual text generation process for GPT-4 model.
        # This is a simulated response.
        return "Simulated ingest"
