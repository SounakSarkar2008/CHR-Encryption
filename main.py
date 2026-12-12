#Encoder-Decoder Final

import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *

# Ensure the working directory is set correctly
basedir = os.path.dirname(os.path.abspath(__file__))

def load_pixmap(filename, scale_width=None):
    path = os.path.join(basedir, filename)
    pixmap = QPixmap(path)
    if pixmap.isNull():
        print(f"[ERROR] Failed to load image: {filename}")
    elif scale_width:
        pixmap = pixmap.scaledToWidth(scale_width, Qt.SmoothTransformation)
    return pixmap

# Dark red + black style
dark_style = """
    QWidget {
        background-color: #0a0000;
        color: #ff3333;
        font-family: Consolas;
        font-size: 20px;
    }
    QPushButton {
        background-color: #330000;
        border: 1px solid #ff3333;
        padding: 5px;
    }
    QPushButton:hover {
        background-color: #660000;
    }
    QLineEdit {
        background-color: #260000;
        border: 1px solid #ff3333;
        padding: 4px;
    }
    QPlainTextEdit {
        background-color: #260000;
        border: 1px solid #ff3333;
        padding: 4px;
    }
    QTextEdit {
        background-color: #260000;
        border: 1px solid #ff3333;
        padding: 4px;
    }
"""

class EncryptorWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Encrypt Text")
         
        self.setStyleSheet(dark_style)
        self.setGeometry(100, 100, 600, 600)

        layout = QVBoxLayout()

        img_label = QLabel()
        img_label.setPixmap(load_pixmap("img1.png", scale_width=200))
        img_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(img_label)

        self.data = QPlainTextEdit()
        self.data.setPlaceholderText("Enter text to encrypt")
        self.key = QLineEdit()
        self.key.setPlaceholderText("Enter key")

        self.result = QTextEdit()
        self.result.setReadOnly(True)

        encrypt_btn = QPushButton("Encrypt")
        encrypt_btn.clicked.connect(self.encrypt)

        layout.addWidget(self.data)
        layout.addWidget(self.key)
        layout.addWidget(encrypt_btn)
        layout.addWidget(QLabel("Encrypted Output:"))
        layout.addWidget(self.result)

        self.setLayout(layout)

    def encrypt(self):
        textdata = list(self.data.toPlainText())
        key = self.key.text()
        keyindex = [ord(i) for i in list(key)] * len(textdata)
        while len(textdata) != len(keyindex):
            keyindex.pop()
        newtext = ""
        for i in range(len(textdata)):
            var = ord(textdata[i]) + keyindex[i]
            newtext += str(var) + "."
        self.result.setText(newtext)


class DecryptorWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Decrypt Text")
         
        self.setStyleSheet(dark_style)
        self.setGeometry(100, 100, 600, 600)

        layout = QVBoxLayout()

        img_label = QLabel()
        img_label.setPixmap(load_pixmap("img2.png", scale_width=200))
        img_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(img_label)

        self.data = QPlainTextEdit()
        self.data.setPlaceholderText("Enter encrypted data")
        self.key = QLineEdit()
        self.key.setPlaceholderText("Enter key")

        self.result = QTextEdit()
        self.result.setReadOnly(True)

        decrypt_btn = QPushButton("Decrypt")
        decrypt_btn.clicked.connect(self.decrypt)

        layout.addWidget(self.data)
        layout.addWidget(self.key)
        layout.addWidget(decrypt_btn)
        layout.addWidget(QLabel("Decrypted Output:"))
        layout.addWidget(self.result)

        self.setLayout(layout)

    def decrypt(self):
        checker = self.data.toPlainText().split(".")
        key = self.key.text()
        keyindex = [ord(i) for i in list(key)] * len(checker)
        checker = list(filter(None, checker))
        while len(checker) != len(keyindex):
            keyindex.pop()

        newtext = ""
        for i in range(len(checker)):
            newtext += chr(int(checker[i]) - keyindex[i])
        self.result.setText(newtext)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("The Crypt")
         
        self.setStyleSheet(dark_style)
        self.setGeometry(100, 100, 400, 400)

        layout = QVBoxLayout()

        title = QLabel("Welcome to The Crypt")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 30px; font-weight: bold;")

        image = QLabel()
        image.setPixmap(load_pixmap("main.png", scale_width=200))
        image.setAlignment(Qt.AlignCenter)

        encrypt_btn = QPushButton("Encrypt Data")
        decrypt_btn = QPushButton("Decrypt Data")

        encrypt_btn.clicked.connect(self.open_encrypt)
        decrypt_btn.clicked.connect(self.open_decrypt)

        layout.addWidget(title)
        layout.addWidget(image)
        layout.addWidget(encrypt_btn)
        layout.addWidget(decrypt_btn)

        self.setLayout(layout)

    def open_encrypt(self):
        self.encrypt_window = EncryptorWindow()
        self.encrypt_window.show()

    def open_decrypt(self):
        self.decrypt_window = DecryptorWindow()
        self.decrypt_window.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
