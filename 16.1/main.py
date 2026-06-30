import sys
import requests
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt


def convert():
    try:
        rubles = float(input_field.text().replace(",", "."))
        url = "https://www.cbr-xml-daily.ru/daily_json.js"

        response = requests.get(url, timeout=5)
        data = response.json()

        usd_rate = data["Valute"]["USD"]["Value"]
        eur_rate = data["Valute"]["EUR"]["Value"]

        usd_res = rubles / usd_rate
        eur_res = rubles / eur_rate

        result_text = (
            f"💵 USD: {usd_res:.2f} $  (курс: {usd_rate:.2f})\n"
            f"💶 EUR: {eur_res:.2f} €  (курс: {eur_rate:.2f})"
        )

        result_label.setText(result_text)
        result_label.setStyleSheet("color: #1565C0; font-size: 14px; font-weight: bold;")
    except ValueError:
        result_label.setText("Введите корректное число!")
        result_label.setStyleSheet("color: #C62828; font-size: 14px; font-weight: bold;")
    except Exception as e:
        print("Ошибка:", e)
        result_label.setText("Ошибка сервера ЦБ!")
        result_label.setStyleSheet("color: #C62828; font-size: 14px; font-weight: bold;")


app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("Конвертор валют ЦБ")
window.setFixedSize(400, 350)
window.setStyleSheet("background-color: #E3F2FD;")

layout = QVBoxLayout()
layout.setSpacing(15)
layout.setContentsMargins(40, 30, 40, 30)

title = QLabel("Конвертор валют (из RUB)")
title.setAlignment(Qt.AlignmentFlag.AlignCenter)
title.setStyleSheet("font-size: 20px; font-weight: bold; color: #1565C0;")
layout.addWidget(title)

input_field = QLineEdit()
input_field.setPlaceholderText("Введите сумму в рублей")
input_field.setStyleSheet(
    "font-size: 14px; padding: 8px; border-radius: 8px; border: 2px solid #90CAF9; background: white; color: #1565C0;")
layout.addWidget(input_field)

info_label = QLabel("Конвертация в USD и EUR по курсу ЦБ РФ")
info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
info_label.setStyleSheet("font-size: 12px; color: #1976D2; font-style: italic;")
layout.addWidget(info_label)

btn = QPushButton("Конвертировать")
btn.setStyleSheet(
    "font-size: 14px; font-weight: bold; padding: 10px; border-radius: 8px; background: #1976D2; color: white;")
btn.setCursor(Qt.CursorShape.PointingHandCursor)
btn.clicked.connect(convert)
layout.addWidget(btn)

result_label = QLabel("")
result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
result_label.setStyleSheet("font-size: 14px; color: #1565C0;")
layout.addWidget(result_label)

window.setLayout(layout)
window.show()
sys.exit(app.exec())