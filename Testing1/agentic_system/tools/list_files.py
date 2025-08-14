import os

def run(folder_path: str, only_folders: bool = False) -> str:
    try:
        import string
        def find_folder_globally(folder_name):
            found_paths = []
            # Try all drives from C to Z
            for drive in string.ascii_uppercase:
                drive_path = f"{drive}:\\"
                if os.path.exists(drive_path):
                    for root, dirs, _ in os.walk(drive_path):
                        if folder_name.lower() in [d.lower() for d in dirs]:
                            found_paths.append(os.path.join(root, folder_name))
            return found_paths

        folder_path = os.path.expanduser(folder_path)
        abs_path = os.path.abspath(folder_path)
        if os.path.exists(abs_path):
            target_path = abs_path
        else:
            # If not absolute or doesn't exist, search globally
            folder_name = os.path.basename(folder_path)
            found = find_folder_globally(folder_name)
            if not found:
                return f"Folder '{folder_name}' not found anywhere on this system."
            # If multiple, pick the first (or return all)
            target_path = found[0]
        if only_folders:
            items = [f for f in os.listdir(target_path) if os.path.isdir(os.path.join(target_path, f))]
        else:
            items = os.listdir(target_path)
        return f"Listing for: {target_path}\n" + ("\n".join(items) if items else "<empty>")
    except Exception as e:
        return f"Failed to list files: {e}"
