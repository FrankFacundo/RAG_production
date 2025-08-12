import os


class MyFiles:
    pathdir_docs = "/app/docs"

    def __init__(self):
        pass

    @staticmethod
    def get_directory_structure(path: str) -> dict:
        structure = []
        for entry in os.listdir(path):
            print(entry)
            full_path = os.path.join(path, entry)

            if os.path.isdir(full_path):
                structure.append({entry: MyFiles.get_directory_structure(full_path)})
            else:
                structure.append(entry)

        return structure

    def get_docs_structure(self) -> dict:
        return MyFiles.get_directory_structure(MyFiles.pathdir_docs)
