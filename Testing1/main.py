import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from agentic_system.ui.chatbox import ChatBox
from agentic_system.agent import process_user_input
from dotenv import load_dotenv
from agentic_system.tools import write_file

while True:
    cmd = input("Enter command: ").strip().lower()

    if cmd.startswith("write file"):
        # Example command: write file test.txt This is my content
        parts = cmd.split(" ", 3)  # Split into max 4 parts
        if len(parts) < 4:
            print("Usage: write file <filename> <content>")
        else:
            filename = parts[2]
            content = parts[3]
            print(write_file.run(filename, content))


if __name__ == "__main__":
    load_dotenv()
    app = QApplication(sys.argv)
    
    # Enable high DPI scaling
    app.setAttribute(Qt.AA_EnableHighDpiScaling)
    app.setAttribute(Qt.AA_UseHighDpiPixmaps)
    
    chatbox = ChatBox(process_callback=process_user_input)
    chatbox.show()
    
    sys.exit(app.exec())