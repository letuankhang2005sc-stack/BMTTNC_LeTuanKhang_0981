# -*- coding: utf-8 -*-
import sys
from PyQt5 import QtCore, QtGui, QtWidgets

# --- THƯ VIỆN XỬ LÝ ECC (ECDSA) ---
from Crypto.PublicKey import ECC
from Crypto.Hash import SHA256
from Crypto.Signature import DSS
import binascii

# =========================================================
# 1. LỚP GIAO DIỆN (Giữ nguyên cấu trúc file UI của đại ka)
# =========================================================
class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(716, 444)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(320, 330, 91, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton.setFont(font)
        self.pushButton.setObjectName("pushButton")
        
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(530, 330, 81, 41))
        font = QtGui.QFont()
        font.setPointSize(16)
        self.pushButton_2.setFont(font)
        self.pushButton_2.setObjectName("pushButton_2")
        
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(270, 20, 181, 51))
        font = QtGui.QFont()
        font.setPointSize(22)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(120, 120, 131, 31))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(120, 230, 111, 21))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        
        self.textEdit = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit.setGeometry(QtCore.QRect(280, 110, 371, 71))
        self.textEdit.setObjectName("textEdit")
        
        self.textEdit_2 = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit_2.setGeometry(QtCore.QRect(280, 230, 371, 61))
        self.textEdit_2.setObjectName("textEdit_2")
        
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 716, 21))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "ECC Cipher Tool"))
        self.pushButton.setText(_translate("MainWindow", "Sign"))
        self.pushButton_2.setText(_translate("MainWindow", "Verify")) # Sửa chữ hiển thị cho chuẩn
        self.label.setText(_translate("MainWindow", "ECC CIPHER"))
        self.label_2.setText(_translate("MainWindow", "Information"))
        self.label_3.setText(_translate("MainWindow", "Signature"))


# =========================================================
# 2. LỚP XỬ LÝ LOGIC (Ký số & Xác thực bằng thuật toán ECC)
# =========================================================
class ECCApplication(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Tự động tạo cặp khóa ECC ngẫu nhiên khi mở ứng dụng (Dùng curve chuẩn NIST P-256)
        self.private_key = ECC.generate(curve='p256')
        self.public_key = self.private_key.public_key()
        
        # Mồi sẵn dòng thông báo vào ô dữ liệu cho đại ka dễ thấy
        self.ui.textEdit.setPlainText("...")

        # 🔗 KẾT NỐI NÚT BẤM VỚI HÀM XỬ LÝ (Tuyệt đối không thêm dấu ngoặc đơn ở cuối hàm)
        self.ui.pushButton.clicked.connect(self.ecc_sign_data)
        self.ui.pushButton_2.clicked.connect(self.ecc_verify_data)

    # ✍️ 1. Hàm Ký Số ECC (Sign)
    def ecc_sign_data(self):
        try:
            info_text = self.ui.textEdit.toPlainText()
            if not info_text or info_text == "...":
                self.ui.textEdit_2.setPlainText("Lỗi: Hãy nhập nội dung vào ô Information trước!")
                return
            
            # Bước 1: Băm nội dung văn bản bằng SHA-256 (bắt buộc dạng byte)
            data_hash = SHA256.new(info_text.encode('utf-8'))
            
            # Bước 2: Dùng Private Key để tạo chữ ký dạng DSS (ECDSA)
            signer = DSS.new(self.private_key, 'fips-186-3')
            signature_bytes = signer.sign(data_hash)
            
            # Bước 3: Đổi signature dạng bytes sang dạng chuỗi Hex để hiển thị lên màn hình
            hex_signature = binascii.hexlify(signature_bytes).decode('utf-8')
            self.ui.textEdit_2.setPlainText(hex_signature)
            
            # Thông báo thành công nhỏ dưới thanh trạng thái statusbar
            self.ui.statusbar.showMessage("Hệ thống: Ký số ECC thành công!", 3000)
        except Exception as e:
            self.ui.textEdit_2.setPlainText(f"Lỗi khi ký số ECC: {str(e)}")

    # 🧐 2. Hàm Xác Thực Chữ Ký ECC (Verify)
    def ecc_verify_data(self):
        try:
            info_text = self.ui.textEdit.toPlainText()
            hex_signature = self.ui.textEdit_2.toPlainText()
            
            if not info_text or not hex_signature:
                self.ui.statusbar.showMessage("Lỗi: Thiếu Information hoặc Signature để xác thực!", 4000)
                return
            
            # Bước 1: Tái tạo lại mã băm SHA-256 từ ô nội dung hiện tại
            data_hash = SHA256.new(info_text.encode('utf-8'))
            
            # Bước 2: Khôi phục chuỗi kí tự Hex ở ô Signature về dạng bytes ban đầu
            signature_bytes = binascii.unhexlify(hex_signature.encode('utf-8'))
            
            # Bước 3: Khởi tạo bộ xác thực bằng Public Key
            verifier = DSS.new(self.public_key, 'fips-186-3')
            
            # Bước 4: Kiểm tra tính đúng đắn
            verifier.verify(data_hash, signature_bytes)
            
            # Nếu chạy mượt đến đây không lỗi => Chữ ký chuẩn
            QtWidgets.QMessageBox.information(self, "Kết quả", "XÁC THỰC THÀNH CÔNG!\nChữ ký ECC chính xác, văn bản toàn vẹn.")
        except (ValueError, TypeError):
            # Nếu nội dung bị sửa hoặc signature sai, thư viện sẽ ném lỗi ValueError
            QtWidgets.QMessageBox.critical(self, "Cảnh báo", "XÁC THỰC THẤT BẠI!\nChữ ký không hợp lệ hoặc nội dung đã bị sửa đổi.")
        except Exception as e:
            self.ui.statusbar.showMessage(f"Lỗi hệ thống: {str(e)}", 4000)


# =========================================================
# 3. LUỒNG CHẠY ỨNG DỤNG
# =========================================================
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    main_window = ECCApplication()
    main_window.show()
    sys.exit(app.exec_())