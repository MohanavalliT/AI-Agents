import os
import subprocess

def run(app_name: str) -> str:
    try:
        app_name_lower = app_name.lower()

        if app_name_lower == "notepad":
            subprocess.Popen(["notepad.exe"])
        elif app_name_lower == "chrome":
            subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe"])
        elif app_name_lower in ["vscode", "visual studio code"]:
            subprocess.Popen([r"C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\Code.exe"])
        elif app_name_lower in ["calculator", "calc"]:
            subprocess.Popen(["calc.exe"])
        elif app_name_lower in ["word", "microsoft word"]:
            # Common path for Microsoft Word, may vary by installation
            word_path = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"
            if not os.path.exists(word_path):
                # Try 32-bit Office path
                word_path = r"C:\Program Files (x86)\Microsoft Office\root\Office16\WINWORD.EXE"
            if os.path.exists(word_path):
                subprocess.Popen([word_path])
            else:
                return "Microsoft Word not found on this system."
        else:
            # Try to open any other application by name
            subprocess.Popen([app_name])

        return f"Opened {app_name}"

    except Exception as e:
        return f"Failed to open {app_name}: {e}"
