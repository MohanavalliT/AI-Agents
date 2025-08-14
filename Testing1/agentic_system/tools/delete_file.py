import os

def run(file_path: str) -> str:
    try:
        os.remove(file_path)
        return f"Deleted {file_path}"
    except Exception as e:
        return f"Failed to delete file: {e}"
