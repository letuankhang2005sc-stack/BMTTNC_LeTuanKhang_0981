# -*- coding: utf-8 -*-
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
import requests

try:
    from ecc import Ui_MainWindow
except ImportError:
    from UI.ecc import Ui_MainWindow

class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # 🔗 KẾT NỐI CÁC NÚT BẤM VỚI HÀM XỬ LÝ API
        self.ui.pushButton.clicked.connect(self.call_api_sign)       # Nút Sign
        self.ui.pushButton_2.clicked.connect(self.call_api_verify)   # Nút Verify

        # TỰ ĐỘNG KÍCH HOẠT TẠO KHÓA ECC NGAY KHI MỞ APP ĐỂ TRÁNH LỖI 500
        QtCore.QTimer.singleShot(500, self.auto_gen_keys_on_start)

    def auto_gen_keys_on_start(self):
        """Hàm tự động gọi lên Server để khởi tạo cặp khóa ECC khi vừa mở giao diện"""
        url = "http://127.0.0.1:5000/api/ecc/generate_keys"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                print("Hệ thống: Khởi tạo cặp khóa ECC trên Server thành công.")
            else:
                print("Cảnh báo: Server không trả về cấu trúc khóa mặc định.")
        except Exception as e:
            print(f"Không thể tự động kết nối tạo khóa: {e}")

    # 🔑 1. API Tạo Khóa ECC (Gọi thủ công nếu cần)
    def call_api_gen_keys(self):
        url = "http://127.0.0.1:5000/api/ecc/generate_keys"
        try:
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                QMessageBox.information(self, "Thông báo", data.get("message", "Đã tạo cặp khóa ECC thành công!"))
            else:
                QMessageBox.critical(self, "Lỗi", "Không thể gọi API tạo khóa!")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối tới Backend Server: {e}")

    # ✍️ 2. API Ký Số ECC (Nút Sign)
    def call_api_sign(self):
        url = "http://127.0.0.1:5000/api/ecc/sign"
        text_to_sign = self.ui.textEdit.toPlainText()
        
        if not text_to_sign:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập văn bản vào ô Information!")
            return

        payload = {
            "message": text_to_sign
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                
                # Hiển thị chuỗi chữ ký số lên ô Signature
                self.ui.textEdit_2.setPlainText(data.get("signature", ""))
                
                QMessageBox.information(self, "Thành công", "Signed Successfully")
            else:
                # Nếu vẫn bị lỗi 500, ép hệ thống tạo lại khóa rồi thử lại
                print(f"Server trả về lỗi: {response.status_code}. Tiến hành cấu hình lại khóa...")
                requests.get("http://127.0.0.1:5000/api/ecc/generate_keys")
                QMessageBox.critical(self, "Lỗi Hệ Thống", f"Server báo lỗi {response.status_code}.\nĐã kích hoạt tạo lại khóa, đại ca bấm lại nút Sign lần nữa nhé!")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối đến Backend: {e}")

    # 🧐 3. API Xác Thực Chữ Ký ECC (Nút Verify)
    def call_api_verify(self):
        url = "http://127.0.0.1:5000/api/ecc/verify"
        text_to_verify = self.ui.textEdit.toPlainText()
        signature_data = self.ui.textEdit_2.toPlainText()
        
        if not text_to_verify or not signature_data:
            QMessageBox.warning(self, "Cảnh báo", "Thiếu văn bản gốc hoặc chữ ký số để xác thực!")
            return

        payload = {
            "message": text_to_verify,
            "signature": signature_data
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                
                # Kiểm tra linh hoạt các trường dữ liệu logic trả về từ Backend
                is_verified = data.get("is_verified") or data.get("valid") or ("success" in data.get("message", "").lower())
                
                if is_verified:
                    QMessageBox.information(self, "Kết quả", "Verified Successfully!\nChữ ký chính xác, văn bản toàn vẹn.")
                else:
                    QMessageBox.critical(self, "Cảnh báo", "Verified Fail!\nChữ ký không hợp lệ hoặc dữ liệu bị thay đổi.")
            else:
                QMessageBox.critical(self, "Lỗi Server", "Lỗi xử lý xác thực từ phía Server!")
        except requests.exceptions.RequestException as e:
            QMessageBox.critical(self, "Lỗi kết nối", f"Không thể kết nối đến Backend: {e}")

if __name__ == "__main__":
    from PyQt5 import QtCore
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())