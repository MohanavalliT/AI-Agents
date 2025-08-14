import os
import shutil

def run(src: str = None, dest: str = None, action: str = "move", folder_name: str = None) -> str:
    try:
        # Always create a folder if folder_name is present or action is a folder creation command
        folder_actions = ["mkdir", "create_folder", "make_folder", "new_folder", "folder", "directory"]
        if (not src or src == "") and dest and (
            (action and any(a in action.lower() for a in folder_actions)) or (folder_name is not None)
        ):
            # If folder_name is provided, append it to dest
            if folder_name:
                folder_path = os.path.join(dest, folder_name)
            else:
                folder_path = dest
            os.makedirs(folder_path, exist_ok=True)
            return f"Created folder: {folder_path}"
        if action == "move":
            os.rename(src, dest)
            return f"Moved {src} to {dest}"
        elif action == "copy":
            shutil.copy2(src, dest)
            return f"Copied {src} to {dest}"
        elif action in folder_actions and dest:
            os.makedirs(dest, exist_ok=True)
            return f"Created folder: {dest}"
        else:
            return "Invalid action. Use 'move', 'copy', or 'mkdir'."
    except Exception as e:
        return f"Failed to {action} file: {e}"
