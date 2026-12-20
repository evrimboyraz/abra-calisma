import sys
from PyQt5.QtWidgets import QApplication, QWidget, QInputDialog, QLineEdit


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.baslik = "Pyqt5 Dersleri"
        self.sol = 0
        self.ust = 0
        self.en = 300
        self.boy = 300
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)
        self.SayiGirdisi()
        self.TercihGirdisi()
        self.YaziGirdisi()
        self.show()

    def SayiGirdisi(self):
        sayi, okBasildi = QInputDialog.getInt(self, "GetInt fonksiyonu", "Bir sayı giriniz:", 20, 0, 100)
        if okBasildi:
            print(sayi)

    def TercihGirdisi(self):
        icerik = ["Mavi", "Kırmızı", "Sarı"]
        tercih, okBasildi = QInputDialog.getItem(self, "GetItem fonksiyonu", "Rengini seç:", icerik, 0, False)
        if okBasildi:
            print(tercih + " huydur bende! ")

    def YaziGirdisi(self):
        yazi, okBasildi = QInputDialog.getText(self, "Text girme", "Adınızı girin: ", QLineEdit.Normal, "isim")
        if okBasildi:
            print("Hoşgeldiniz. " + yazi)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())