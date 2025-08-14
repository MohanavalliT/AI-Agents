import os
import fnmatch

def run(folder_path: str, pattern: str = "*") -> str:
    try:
        matches = []
        for root, dirs, files in os.walk(folder_path):
            # Search for matching folders
            for dirname in fnmatch.filter(dirs, pattern):
                matches.append(os.path.join(root, dirname))
            # Search for matching files
            for filename in fnmatch.filter(files, pattern):
                matches.append(os.path.join(root, filename))
        return "\n".join(matches) if matches else "No files or folders found."
    except Exception as e:
        return f"Failed to search files or folders: {e}"
