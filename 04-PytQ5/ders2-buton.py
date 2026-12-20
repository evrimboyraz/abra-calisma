import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

#Buton atama

def window():
    app = QApplication(sys.argv)
    ekran=QDialog()

    #Buton1 düzenlemesi
    b1 = QPushButton(ekran)
    b1.setText("Başlat")
    b1.move(20,20)
    b1.clicked.connect(b1_tiklandi)#tıklama fonksiyonu

    #Buton2 düzenlemesi
    b2=QPushButton(ekran)
    b2.setText("Durdur")
    b2.move(300,20)
    b2.clicked.connect(b2_tiklandi)

    #Ekran düzenlemesi
    ekran.setGeometry(100,100,200,40)
    ekran.setWindowTitle("Evrim.net")
    ekran.show()
    sys.exit(app.exec_())#çıkış fonksiyonu

def b1_tiklandi():
    print("Birinci butona Başlat'a tıklandı.")


def b2_tiklandi():
    print("İkinci buton Durdur'a tıklandı.")


if __name__ == "__main__":
    window()




