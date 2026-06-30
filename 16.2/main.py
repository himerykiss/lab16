import sys
import requests
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap


def generate_qr():
    text = input_field.text().strip()
    if not text:
        result_label.setText("Введите текст или ссылку!")
        result_label.setStyleSheet("color: #C62828; font-size: 14px; font-weight: bold;")
        qr_image_label.clear()
        return

    url = f"https://api.qrserver.com/v1/create-qr-code/?size=200x200&data={requests.utils.quote(text)}"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            pixmap = QPixmap()
            pixmap.loadFromData(response.content)

            qr_image_label.setPixmap(pixmap)
            result_label.setText("QR-код успешно сгенерирован!")
            result_label.setStyleSheet("color: #1565C0; font-size: 14px; font-weight: bold;")
        else:
            result_label.setText("Ошибка сервера API!")
            result_label.setStyleSheet("color: #C62828; font-size: 14px; font-weight: bold;")

    except Exception as e:
        print("Ошибка:", e)
        result_label.setText("Ошибка соединения с сетью!")
        result_label.setStyleSheet("color: #C62828; font-size: 14px; font-weight: bold;")


app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Генератор QR-кодов")
window.setFixedSize(420, 480)
window.setStyleSheet("background-color: #E3F2FD;")

layout = QVBoxLayout()
layout.setSpacing(12)
layout.setContentsMargins(40, 25, 40, 25)

title = QLabel("Генератор QR-кодов")
title.setAlignment(Qt.AlignmentFlag.AlignCenter)
title.setStyleSheet("font-size: 20px; font-weight: bold; color: #1565C0;")
layout.addWidget(title)

input_field = QLineEdit()
input_field.setPlaceholderText("Вставьте ссылку или текст здесь")
input_field.setStyleSheet(
    "font-size: 14px; padding: 8px; border-radius: 8px; border: 2px solid #90CAF9; background: white; color: #1565C0;")
layout.addWidget(input_field)

btn = QPushButton("Создать QR-код")
btn.setStyleSheet(
    "font-size: 14px; font-weight: bold; padding: 10px; border-radius: 8px; background: #1976D2; color: white;")
btn.setCursor(Qt.CursorShape.PointingHandCursor)
btn.clicked.connect(generate_qr)
layout.addWidget(btn)

result_label = QLabel("")
result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
result_label.setStyleSheet("font-size: 14px; color: #1565C0;")
layout.addWidget(result_label)

qr_image_label = QLabel()
qr_image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
layout.addWidget(qr_image_label)

window.setLayout(layout)
window.show()
sys.exit(app.exec())