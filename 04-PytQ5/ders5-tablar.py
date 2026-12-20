import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout,
                             QTabWidget, QMainWindow, QPushButton)


class App(QMainWindow):#Hazır bir pencere şablonu
    def __init__(self):
        super().__init__()#hep yazılması lazım şablonun hazırlıkları yapar
        self.title = "PYQT dersi"
        self.sol = 200
        self.ust = 300
        self.en = 400
        self.boy = 200
        self.setWindowTitle(self.title)#pencere başlığı
        self.setGeometry(self.sol, self.ust, self.en, self.boy)#x,y , genişlik,yükseklik

        self.tab_app = Tablar(self)#içerik alanını(tablar)oluşturup pencerenin ortasına yerleşir
        self.setCentralWidget(self.tab_app)#içeriğini çağırıyor
        self.show()


class Tablar(QWidget):
    def __init__(self, temel):
        super().__init__(temel)
        self.arayuz = QVBoxLayout(self)#layout olması lazım pencere büyüp küçülürken boyutunu koruyor

        # Tabları oluşturma
        self.tablar = QTabWidget()#sekme cubugu+sayfa alanı
        self.tab1 = QWidget()#1.sayfa(boş kutu)
        self.tab2 = QWidget()#2.sayfa(boş kutu)
        self.tablar.resize(300, 200)
        #Qtabwidget sekmelerin kendisi tab1 tab2 ise sekmelere tıklanınca görünecek boş sayfa

        # Tabları isimlendirme
        self.tablar.addTab(self.tab1, "Tab1")#bu sayfayı tab1 yazan bir sekme olarak ekle
        self.tablar.addTab(self.tab2, "Tab2")

        # Tab 1 içeriği
        self.tab1_layout = QVBoxLayout(self.tab1)#layout tab1 syfsını içini düzenleyecek self.tab1 hangi kutuya ait oldugunu söylüyo
        self.button_tab1 = QPushButton("Ben kimim?")#butonu ekleyip layouta ekliyoruz
        self.tab1_layout.addWidget(self.button_tab1)
        self.button_tab1.clicked.connect(self.tiklama1)
        #butona tıklanınca tiklama1 fonkdiyonunu çalıştır

        # Tab 2 içeriği
        self.tab2_layout = QVBoxLayout(self.tab2)
        self.button_tab2 = QPushButton("Ben kimim?")
        self.tab2_layout.addWidget(self.button_tab2)
        self.button_tab2.clicked.connect(self.tiklama2)

        # Tabları ana layout'a ekleme
        self.arayuz.addWidget(self.tablar)

    def tiklama1(self):
        print("tab1 e ait butonsun")

    def tiklama2(self):
        print("tab2 e ait butonsun")

#programı başlatan kısım
if __name__ == "__main__":
    app = QApplication(sys.argv)#herpyqt programının bir tane olması gereken motoru
    pencere = App()
    sys.exit(app.exec_())