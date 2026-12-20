import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout,
                             QTableWidget, QTableWidgetItem)


class App(QWidget):
    def __init__(self):
        super().__init__()  # QWidget'in özelliklerini miras almak için
        self.title = 'Uygulama'  # başlık
        self.sol = 0  # koordinat
        self.ust = 0
        self.en = 300
        self.boy = 200
        self.initGUI()  # görsel kısmı tanıtma

    def initGUI(self):
        self.setWindowTitle(self.title)  # pencerenin başlığı
        self.setGeometry(self.sol, self.ust, self.en, self.boy)  # x, y, genişlik, yükseklik
        self.tabloOlustur()

        # tabloyu yerleştirme
        self.arayuz = QVBoxLayout()
        self.arayuz.addWidget(self.tabloWidget)
        self.setLayout(self.arayuz)

        # ekrana getirme
        self.show()

    def tabloOlustur(self):
        self.tabloWidget = QTableWidget()
        self.tabloWidget.setRowCount(4)
        self.tabloWidget.setColumnCount(2)
        self.tabloWidget.setItem(0, 0, QTableWidgetItem('No:0,0'))
        self.tabloWidget.setItem(0, 1, QTableWidgetItem('No:0,1'))
        self.tabloWidget.setItem(1, 0, QTableWidgetItem('No:1,0'))
        self.tabloWidget.setItem(1, 1, QTableWidgetItem('No:1,1'))
        self.tabloWidget.setItem(2, 0, QTableWidgetItem('No:2,0'))
        self.tabloWidget.setItem(2, 1, QTableWidgetItem('No:2,1'))
        self.tabloWidget.setItem(3, 0, QTableWidgetItem('No:3,0'))
        self.tabloWidget.setItem(3, 1, QTableWidgetItem('No:3,1'))  # (0,1) yazmıştın

        # çift tıklayınca içeriği versin
        self.tabloWidget.doubleClicked.connect(self.tiklama)

    def tiklama(self):
        for tabloKonum in self.tabloWidget.selectedItems():
            print(tabloKonum.row(), tabloKonum.column(), tabloKonum.text())


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())