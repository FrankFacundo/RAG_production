from ai_backend.modules.vdb.qdrant import QdrantVDB


class VDBFactory:
    def get_vdb(self, type, **kwargs):
        if type == "qdrant":
            return QdrantVDB(**kwargs)
        else:
            raise ValueError("Unknown vector database type specified")
