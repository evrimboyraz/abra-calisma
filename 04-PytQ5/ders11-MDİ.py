import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *


class App(QMainWindow):
    sayac = 0

    def __init__(self):
        super(App, self).__init__(parent=None)
        self.setWindowTitle("MDI Örneği")
        self.mdi = QMdiArea()
        self.setCentralWidget(self.mdi)
        bar = self.menuBar()

        dosya = bar.addMenu("Dosya")
        dosya.addAction("Yeni Pencere")
        dosya.addAction("Pencereleri büyüt")
        dosya.addAction("Pencereleri küçült")
        dosya.triggered[QAction].connect(self.dosya_action)

    def dosya_action(self, a):
        print("İşlem yapıldı")

        if a.text() == "Yeni Pencere":
            App.sayac += 1
            alt = QMdiSubWindow()
            alt.setWidget(QTextEdit())
            alt.setWindowTitle("Alt Pencere " + str(App.sayac))
            self.mdi.addSubWindow(alt)
            alt.show()

        elif a.text() == "Pencereleri büyüt":
            self.mdi.cascadeSubWindows()

        elif a.text() == "Pencereleri küçült":
            self.mdi.tileSubWindows()


if __name__ == "__main__":
    uygulama = QApplication(sys.argv)
    basla = App()
    basla.show()
    sys.exit(uygulama.exec_())