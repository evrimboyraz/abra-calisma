import sys

from PyQt5.QtCore import *

from PyQt5.QtGui import *

from PyQt5.QtWidgets import *

"""
def window():
    app = QApplication(sys.argv)
    w = QWidget()
    yazi = QLabel(w)
    yazi.setText("Evrim")
    w.setGeometry(QRect(100, 100, 200, 50))
    yazi.move(50, 20)
    w.setWindowTitle("PyQt5 Dersleri")
    w.show()
    sys.exit(app.exec_())
"""

class window(QWidget):
    def __init__(self,parent =None):
        super().__init__(parent)
        self.resize(200,60)
        self.setWindowTitle("PyQt5 Dersleri")
        self.yazi = QLabel(self)
        self.yazi.setText("Evrim")
        font = QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(20)
        self.yazi.setFont(font)
        self.yazi.move(50,20)
        self.text= QLineEdit(self)
        self.text.setText("Evrim")

 #self.text=... yazıcan
 #qline tek satırlık yazmak istedigimiz
 #qtext çok satırlık
 #qRadio tek seçimlik kutu yuvarlak butom
 #qspinbox sayıyı arttırma azaltma işinde ses seviyesini değiştiren arayüz
 #qscroll yukarı aşağı kaydırma çubuğu
 #qslayder sesi açıp kapama kaydırma şeyleri
 #qmenu menulerde gezinme yapabildigimiz yer
 #qstatusbar yaptıgımız işleri gösteriyor
 #qtool yukarda olan ek bar alt tuşuna bastıgımızds çıkan kısım
 #qlis liste görünümü oluşturur
 #qPix resim atabilirz
 #qdialog bi yere uyarı atar

def main():
    app = QApplication(sys.argv)
    ekran = window()
    ekran.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()







