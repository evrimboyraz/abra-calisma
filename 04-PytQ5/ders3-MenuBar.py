import sys                              # Python'un sistem araçları
from PyQt5.QtGui import *               # yazı tipi, ikon vb. (burada kullanılmıyor)
from PyQt5.QtCore import *              # temel araçlar (burada kullanılmıyor)
from PyQt5.QtWidgets import QMainWindow, QApplication, QAction, QWidget  # pencere parçaları

class App(QMainWindow):                 # kendi pencere planın
    def __init__(self):                 # pencere oluşurken ilk çalışan yer
        super().__init__()              # önce hazır pencerenin kurulumunu yap
        self.baslik = "Evrim.net"       # pencere başlığı
        self.sol = 10                   # ekranın solundan uzaklık
        self.ust = 20                   # ekranın üstünden uzaklık
        self.en = 640                   # genişlik
        self.boy = 450                  # yükseklik
        self.arayuz()                   # aşağıdaki fonksiyonu çağır

    def arayuz(self):                   # pencerenin içini kuran fonksiyon
        self.setWindowTitle(self.baslik)                              # başlığı yaz
        self.setGeometry(self.sol, self.ust, self.en, self.boy)       # yer ve boyut

        anaMenu = self.menuBar()                    # üstteki menü çubuğu
        fileMenu = anaMenu.addMenu("File")          # File menüsü
        editMenu = anaMenu.addMenu("edit")          # edit menüsü (boş)
        viewMenu = anaMenu.addMenu("view")          # view menüsü (boş)
        newProject = fileMenu.addMenu("New Project")    # File içinde alt menü
        icerik = newProject.addAction("Python Projesi") # alt menüdeki seçenek
        icerik.triggered.connect(self.tiklandi)         # tıklanınca tiklandi çalışsın

        cikisButon = QAction('Çıkış', self)             # Çıkış seçeneğini oluştur
        cikisButon.setShortcut('Ctrl+Q')                # klavye kısayolu
        cikisButon.setStatusTip('Uygulamayı Kapat')     # alttaki açıklama yazısı
        cikisButon.triggered.connect(self.close)        # tıklanınca pencereyi kapat
        fileMenu.addAction(cikisButon)                  # File menüsüne ekle
        self.statusBar()                                # açıklamanın görüneceği çubuk

    def tiklandi(self):                 # tıklanınca yapılacak iş
        print("tiklandi")               # konsola yaz

if __name__ == "__main__":              # bu dosya doğrudan çalıştırıldıysa
    app = QApplication(sys.argv)        # uygulamayı başlat
    calis = App()                       # planından bir pencere yap
    calis.show()                        # göster
    sys.exit(app.exec_())               # kapatılana kadar açık tut