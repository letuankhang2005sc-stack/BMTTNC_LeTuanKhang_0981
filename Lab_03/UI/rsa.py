# -*- coding: utf-8 -*-
import sys
from PyQt5 import QtCore, QtGui, QtWidgets

# --- THƯ VIỆN XỬ LÝ RSA ---
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
from Crypto.Hash import SHA256
from Crypto.Signature import pkcs1_15
import binascii

# =========================================================
# 1. LỚP GIAO DIỆN (Giữ nguyên cấu trúc file UI của đại ka)
# =========================================================
class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(800, 594)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(280, 20, 241, 71))
        font = QtGui.QFont()
        font.setFamily("MS Shell Dlg 2")
        font.setPointSize(28)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(10, 110, 101, 31))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(10, 260, 111, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(400, 110, 111, 31))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.label_4.setFont(font)
        self.label_4.setObjectName("label_4")
        
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(400, 250, 101, 51))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.label_5.setFont(font)
        self.label_5.setObjectName("label_5")
        
        self.textEdit = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit.setGeometry(QtCore.QRect(120, 110, 251, 101))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.textEdit.setFont(font)
        self.textEdit.setObjectName("textEdit")
        
        self.textEdit_2 = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit_2.setGeometry(QtCore.QRect(120, 270, 251, 101))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.textEdit_2.setFont(font)
        self.textEdit_2.setObjectName("textEdit_2")
        
        self.textEdit_3 = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit_3.setGeometry(QtCore.QRect(510, 110, 251, 101))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.textEdit_3.setFont(font)
        self.textEdit_3.setObjectName("textEdit_3")
        
        self.textEdit_4 = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit_4.setGeometry(QtCore.QRect(510, 270, 251, 101))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.textEdit_4.setFont(font)
        self.textEdit_4.setObjectName("textEdit_4")
        
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(120, 430, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton.setFont(font)
        self.pushButton.setObjectName("pushButton")
        
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(280, 430, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setObjectName("pushButton_2")
        
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(510, 430, 81, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_3.setFont(font)
        self.pushButton_3.setObjectName("pushButton_3")
        
        self.pushButton_4 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_4.setGeometry(QtCore.QRect(670, 430, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_4.setFont(font)
        self.pushButton_4.setObjectName("pushButton_4")
        
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 800, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "RSA Cipher Tool"))
        self.label.setText(_translate("MainWindow", "RSA CIPHER"))
        self.label_2.setText(_translate("MainWindow", "Plain Text"))
        self.label_3.setText(_translate("MainWindow", "CipherText"))
        self.label_4.setText(_translate("MainWindow", "information"))
        self.label_5.setText(_translate("MainWindow", "Signature"))
        self.pushButton.setText(_translate("MainWindow", "Encrypt"))
        self.pushButton_2.setText(_translate("MainWindow", "Decrypt"))
        self.pushButton_3.setText(_translate("MainWindow", "Sign"))
        self.pushButton_4.setText(_translate("MainWindow", "Verify"))


# =========================================================
# 2. LỚP XỬ LÝ LOGIC (Kết nối nút bấm và Thuật toán)
# =========================================================
class RSAApplication(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Tự động tạo khóa ngẫu nhiên khi khởi chạy ứng dụng
        self.key = RSA.generate(2048)
        self.private_key = self.key
        self.public_key = self.key.publickey()
        
        # Hiển thị thông tin Key lên ô "information" cho trực quan
        self.ui.textEdit_3.setPlainText("Đã tự động tạo cặp khóa RSA 2048-bit thành công!")

        # 🔗 KẾT NỐI CÁC NÚT BẤM VỚI HÀM XỬ LÝ (Không thêm dấu ngoặc đơn ở cuối)
        self.ui.pushButton.clicked.connect(self.encrypt_data)
        self.ui.pushButton_2.clicked.connect(self.decrypt_data)
        self.ui.pushButton_3.clicked.connect(self.sign_data)
        self.ui.pushButton_4.clicked.connect(self.verify_data)

    # 🔒 1. Hàm Mã Hóa (Encrypt)
    def encrypt_data(self):
        try:
            plain_text = self.ui.textEdit.toPlainText()
            if not plain_text:
                self.ui.textEdit_2.setPlainText("Lỗi: Hãy nhập Plain Text trước!")
                return
            
            cipher = PKCS1_v1_5.new(self.public_key)
            cipher_bytes = cipher.encrypt(plain_text.encode('utf-8'))
            
            # Chuyển dữ liệu binary sang chuỗi Hex để hiển thị lên màn hình
            hex_cipher = binascii.hexlify(cipher_bytes).decode('utf-8')
            self.ui.textEdit_2.setPlainText(hex_cipher)
        except Exception as e:
            self.ui.textEdit_2.setPlainText(f"Lỗi mã hóa: {str(e)}")

    # 🔓 2. Hàm Giải Mã (Decrypt)
    def decrypt_data(self):
        try:
            hex_cipher = self.ui.textEdit_2.toPlainText()
            if not hex_cipher:
                self.ui.textEdit.setPlainText("Lỗi: Không có CipherText để giải mã!")
                return
            
            cipher_bytes = binascii.unhexlify(hex_cipher.encode('utf-8'))
            cipher = PKCS1_v1_5.new(self.private_key)
            
            # Giải mã (Sử dụng sentinel phòng trường hợp giải mã thất bại)
            sentinel = "Lỗi giải mã!"
            decrypted_bytes = cipher.decrypt(cipher_bytes, sentinel)
            
            self.ui.textEdit.setPlainText(decrypted_bytes.decode('utf-8'))
        except Exception as e:
            self.ui.textEdit.setPlainText(f"Lỗi giải mã: Khóa sai hoặc dữ liệu lỗi! ({str(e)})")

    # ✍️ 3. Hàm Ký Số (Sign)
    def sign_data(self):
        try:
            plain_text = self.ui.textEdit.toPlainText()
            if not plain_text:
                self.ui.textEdit_4.setPlainText("Lỗi: Hãy nhập dữ liệu vào Plain Text trước khi ký!")
                return
            
            # Băm dữ liệu bằng SHA-256 trước khi ký
            data_hash = SHA256.new(plain_text.encode('utf-8'))
            signature = pkcs1_15.new(self.private_key).sign(data_hash)
            
            # Chuyển chữ ký dạng byte sang Hex để hiển thị
            hex_signature = binascii.hexlify(signature).decode('utf-8')
            self.ui.textEdit_4.setPlainText(hex_signature)
            self.ui.textEdit_3.setPlainText("Đã tạo chữ ký số thành công cho Plain Text!")
        except Exception as e:
            self.ui.textEdit_4.setPlainText(f"Lỗi ký: {str(e)}")

    # 🧐 4. Hàm Xác Thực Chữ Ký (Verify)
    def verify_data(self):
        try:
            plain_text = self.ui.textEdit.toPlainText()
            hex_signature = self.ui.textEdit_4.toPlainText()
            
            if not plain_text or not hex_signature:
                self.ui.textEdit_3.setPlainText("Lỗi: Thiếu Plain Text hoặc Chữ ký để xác thực!")
                return
            
            data_hash = SHA256.new(plain_text.encode('utf-8'))
            signature_bytes = binascii.unhexlify(hex_signature.encode('utf-8'))
            
            # Thực hiện verify
            pkcs1_15.new(self.public_key).verify(data_hash, signature_bytes)
            self.ui.textEdit_3.setPlainText("XÁC THỰC THÀNH CÔNG: Chữ ký số hợp lệ, văn bản nguyên vẹn!")
        except (ValueError, TypeError):
            self.ui.textEdit_3.setPlainText("CẢNH BÁO: Chữ ký không hợp lệ! Văn bản đã bị thay đổi đổi hoặc sai khóa.")
        except Exception as e:
            self.ui.textEdit_3.setPlainText(f"Lỗi hệ thống khi xác thực: {str(e)}")


# =========================================================
# 3. LUỒNG CHẠY CHƯƠNG TRÌNH
# =========================================================
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    main_window = RSAApplication()
    main_window.show()
    sys.exit(app.exec_())