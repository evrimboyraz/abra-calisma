# -*- coding: utf-8 -*-
import sys
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(367, 441)
        Dialog.setSizeIncrement(QtCore.QSize(1, 1))
        self.line_sonuc = QtWidgets.QLineEdit(Dialog)
        self.line_sonuc.setGeometry(QtCore.QRect(0, 30, 331, 31))
        font = QtGui.QFont()
        font.setFamily("Franklin Gothic Medium")
        font.setPointSize(22)
        font.setBold(False)
        font.setWeight(50)
        self.line_sonuc.setFont(font)
        self.line_sonuc.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.line_sonuc.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignTrailing | QtCore.Qt.AlignVCenter)
        self.line_sonuc.setDragEnabled(False)
        self.line_sonuc.setObjectName("line_sonuc")
        self.gridLayoutWidget = QtWidgets.QWidget(Dialog)
        self.gridLayoutWidget.setGeometry(QtCore.QRect(6, 69, 325, 330))
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")
        self.gridLayout = QtWidgets.QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")

        # (nesne adı, satır, sütun, yazı)
        butonlar = [
            ("btn_parantezac", 1, 0, "("), ("btn_parantezkapa", 1, 1, ")"),
            ("btn_yuzde", 1, 2, "%"), ("btn_bolme", 1, 3, "/"),
            ("btn_7", 2, 0, "7"), ("btn_8", 2, 1, "8"),
            ("btn_9", 2, 2, "9"), ("btn_carpma", 2, 3, "x"),
            ("btn_4", 3, 0, "4"), ("btn_5", 3, 1, "5"),
            ("btn_6", 3, 2, "6"), ("btn_toplama", 3, 3, "+"),
            ("btn_1", 4, 0, "1"), ("btn_2", 4, 1, "2"),
            ("btn_3", 4, 2, "3"), ("btn_cikarma", 4, 3, "-"),
            ("btn_c", 5, 0, "C"), ("btn_teksifir", 5, 1, "0"),
            ("btn_ciftsifir", 5, 2, "00"), ("btn_esit", 5, 3, "="),
        ]
        for ad, satir, sutun, yazi in butonlar:
            b = QtWidgets.QPushButton(self.gridLayoutWidget)
            b.setMinimumSize(QtCore.QSize(60, 60))
            b.setObjectName(ad)
            b.setText(yazi)
            self.gridLayout.addWidget(b, satir, sutun, 1, 1)
            setattr(self, ad, b)

        self.label_isim = QtWidgets.QLabel(Dialog)
        self.label_isim.setGeometry(QtCore.QRect(240, 410, 131, 16))
        self.label_isim.setObjectName("label_isim")
        self.label_isim.setText("MADE BY EVRİM")
        Dialog.setWindowTitle("HesapMakinesi")


class HesapMakinesi(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        self.ui.line_sonuc.clear()

        ekle = {
            "btn_teksifir": "0", "btn_1": "1", "btn_2": "2", "btn_3": "3",
            "btn_4": "4", "btn_5": "5", "btn_6": "6", "btn_7": "7",
            "btn_8": "8", "btn_9": "9", "btn_ciftsifir": "00",
            "btn_toplama": "+", "btn_cikarma": "-", "btn_carpma": "x",
            "btn_bolme": "/", "btn_parantezac": "(", "btn_parantezkapa": ")",
            "btn_yuzde": "%",
        }
        for ad, metin in ekle.items():
            getattr(self.ui, ad).clicked.connect(lambda _, m=metin: self.yaz(m))

        self.ui.btn_c.clicked.connect(self.temizle)
        self.ui.btn_esit.clicked.connect(self.hesapla)
        self.ui.line_sonuc.returnPressed.connect(self.hesapla)

    def yaz(self, metin):
        self.ui.line_sonuc.setText(self.ui.line_sonuc.text() + metin)

    def temizle(self):
        self.ui.line_sonuc.clear()

    def hesapla(self):
        ifade = self.ui.line_sonuc.text()
        if not ifade:
            return
        ifade = ifade.replace("x", "*").replace("%", "/100")
        if any(c not in "0123456789+-*/(). " for c in ifade):
            self.ui.line_sonuc.setText("Hata")
            return
        try:
            sonuc = eval(ifade)
            if isinstance(sonuc, float) and sonuc.is_integer():
                sonuc = int(sonuc)
            self.ui.line_sonuc.setText(str(sonuc))
        except ZeroDivisionError:
            self.ui.line_sonuc.setText("Sıfıra bölünemez")
        except Exception:
            self.ui.line_sonuc.setText("Hata")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    pencere = HesapMakinesi()
    pencere.show()
    sys.exit(app.exec_())