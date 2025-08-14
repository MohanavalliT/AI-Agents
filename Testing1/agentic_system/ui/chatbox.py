from PySide6.QtWidgets import (QDialog, QVBoxLayout, QTextEdit, QLineEdit, 
                              QPushButton, QHBoxLayout, QFrame, QLabel)
from PySide6.QtCore import Qt, QPoint, QSize, QPropertyAnimation, QEasingCurve, QRect
from PySide6.QtGui import QPixmap, QIcon, QColor, QTextCharFormat, QTextCursor
import os

class ChatBox(QDialog):
    def __init__(self, process_callback=None):
        super().__init__()
        self.process_callback = process_callback
        self.is_expanded = True  # Start expanded
        self.is_dark_theme = True
        
        # Basic window setup
        self.setWindowTitle("Agentic Assistant")
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.WindowCloseButtonHint)
        self.setMinimumSize(400, 500)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(10)
        
        # Header with theme toggle
        header = QHBoxLayout()
        self.title = QLabel("Agentic Assistant")
        self.title.setStyleSheet("font-size: 16px; font-weight: bold; color: white;")
        header.addWidget(self.title)
        
        header.addStretch()
        
        self.theme_toggle = QPushButton("☀️")
        self.theme_toggle.setFixedSize(30, 30)
        self.theme_toggle.setStyleSheet("""
            QPushButton {
                border-radius: 15px;
                background-color: #F5F5F5;
                font-size: 14px;
            }
        """)
        self.theme_toggle.clicked.connect(self.toggle_theme)
        header.addWidget(self.theme_toggle)
        
        main_layout.addLayout(header)
        
        # Chat display
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)
        self.chat_display.setStyleSheet("""
            QTextEdit {
                background-color: #34495E;
                color: #ECF0F1;
                border-radius: 10px;
                padding: 10px;
                font-size: 14px;
                border: 1px solid #7B68EE;
            }
        """)
        main_layout.addWidget(self.chat_display, 1)
        
        # Input area
        input_frame = QFrame()
        input_frame.setStyleSheet("background-color: transparent;")
        input_layout = QVBoxLayout(input_frame)
        input_layout.setContentsMargins(0, 0, 0, 0)
        input_layout.setSpacing(5)
        
        self.input_box = QLineEdit()
        self.input_box.setPlaceholderText("Type your command...")
        self.input_box.setStyleSheet("""
            QLineEdit {
                background-color: #34495E;
                color: #ECF0F1;
                border-radius: 15px;
                padding: 8px 15px;
                font-size: 14px;
                border: 1px solid #7B68EE;
            }
        """)
        self.input_box.returnPressed.connect(self.handle_send)
        input_layout.addWidget(self.input_box)
        
        self.send_button = QPushButton("Send")
        self.send_button.setStyleSheet("""
            QPushButton {
                background-color: #7B68EE;
                color: white;
                border-radius: 15px;
                padding: 8px;
                font-size: 14px;
                font-weight: bold;
                border: none;
            }
            QPushButton:hover {
                background-color: #9370DB;
            }
            QPushButton:pressed {
                background-color: #6A5ACD;
            }
        """)
        self.send_button.clicked.connect(self.handle_send)
        input_layout.addWidget(self.send_button)
        
        main_layout.addWidget(input_frame)
        
        # Apply dark theme by default
        self.apply_theme()
        
    def toggle_theme(self):
        self.is_dark_theme = not self.is_dark_theme
        self.apply_theme()
        self.theme_toggle.setText("🌙" if self.is_dark_theme else "☀️")
        
    def apply_theme(self):
        if self.is_dark_theme:
            self.setStyleSheet("""
                QDialog {
                    background-color: #2C3E50;
                    border-radius: 15px;
                    border: 2px solid #7B68EE;
                }
            """)
        else:
            self.setStyleSheet("""
                QDialog {
                    background-color: #F5F5F5;
                    border-radius: 15px;
                    border: 2px solid #7B68EE;
                }
            """)
            
    def handle_send(self):
        user_input = self.input_box.text().strip()
        if user_input:
            self.append_message("You", user_input)
            self.input_box.clear()
            
            if self.process_callback:
                try:
                    response = self.process_callback(user_input)
                except Exception as e:
                    response = f"Error: {e}"
                self.append_message("Assistant", response)
                
    def append_message(self, sender, message):
        cursor = self.chat_display.textCursor()
        cursor.movePosition(QTextCursor.End)
        
        sender_format = QTextCharFormat()
        sender_format.setFontWeight(700)
        sender_format.setForeground(QColor("#7B68EE" if sender == "Assistant" else "#1ABC9C"))
        
        text_format = QTextCharFormat()
        text_format.setForeground(QColor("#ECF0F1" if self.is_dark_theme else "#333333"))
        
        cursor.insertText(f"{sender}: ", sender_format)
        cursor.insertText(f"{message}\n\n", text_format)
        self.chat_display.ensureCursorVisible()