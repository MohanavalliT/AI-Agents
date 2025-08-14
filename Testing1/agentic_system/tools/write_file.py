def run(file_path: str, content: str) -> str:
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"File saved to {file_path}"
    except Exception as e:
        return f"Failed to write file: {e}"
