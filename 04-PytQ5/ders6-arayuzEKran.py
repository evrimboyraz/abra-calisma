import sys #kütüphaneyi çağır
#sistem modulu sysargv ve sys exit için lazım

from PyQt5.QtGui import* #QtGui=ikn renk font gibi görsel şeyler
#o modüldeki herşeyi getir

from PyQt5.QtCore import* #Temel işlevler(zamanlayıcı,sinyal alt yapı gibi)

from PyQt5.QtWidgets import*#pencere buton mesaj kutusu gibi parçalar


def ekran():#programı ekran içine koyuyor
    app = QApplication(sys.argv)#aplication programın motoru
    w = QWidget()#boş bir pencere oluşturur
    w.setWindowTitle("PYQT5 ders 8")#pencerenin üst çubuk başlığını belirler
    w.setGeometry(300,400,300,200)#ekranın soluncan kaç piksel uzak

    #Ana ekran buton düzeni
    buton1 = QPushButton(w)#buton oluşturur(w) bunu yazmasan başka sekme gibi açılır
    buton1.setText("Bilgilendirme!")#buton üstündeki yazı
    buton1.move(100,50)#butonun konumu
    buton1.clicked.connect(bilgilendirme)#butona tıklanınca bilgilendirme fonksiyonu çalışır

    w.show()#pencereyi ekrana gösterir
    sys.exit(app.exec_())#olay döngüsünü başlatır pencere kapanınca programı sonlandırır

def bilgilendirme():
    msg = QMessageBox()#boş bir mesaj kutusu oluşturur
    msg.setIcon(QMessageBox.Information)#mesagebox uyarı
    msg.setText("Bu Bir Bilgilendirme mesajıdır")#kutunun ana büyük yazısı
    msg.setInformativeText("Bu ek bilgilendirme içeren yazıdır")
    msg.setText("Bilgilendirme Kutusu")
    msg.setDetailedText("Detaylar bunlardır")
    msg.exec_()

if __name__ == "__main__":
    ekran()


 #widget:ekrandaki her parça :buton,yazı kutusu...
 #ebevyen(parent):misalQpushbutton(w)
 #sinyal:widgetin verdiği haber örn:clicked=tıkladım
 #slot:sinyal gelince çalışan fonksiyon misal bilgilendirme()
