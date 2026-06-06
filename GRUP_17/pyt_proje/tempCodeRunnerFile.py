import sys
import json
import os
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTableWidgetItem, 
                             QMessageBox, QHeaderView, QAbstractItemView)
from PyQt5.QtCore import QDate
class AnaUygulama(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Araç Kiralama Otomasyonu")
        self.resize(1100, 800)
        self.setStyleSheet("QMainWindow { background-color:#36454F; }")
        self.centralwidget = QtWidgets.QWidget(self)
        self.setCentralWidget(self.centralwidget)
        self.mainLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.groupBox = QtWidgets.QGroupBox("Araç Bilgileri")
        self.groupBox.setStyleSheet("QGroupBox { color: white; border: 1px solid #A9A9A9; border-radius: 5px; margin-top: 10px; padding: 10px; } QLabel { color: white; }")
        self.vbox1 = QtWidgets.QVBoxLayout(self.groupBox)
        self.txt_plaka = QtWidgets.QLineEdit()
        self.cmb_marka = QtWidgets.QComboBox()
        self.cmb_marka.addItems(["BMW", "Mercedes", "Alfa Romeo", "Toyota", "Tofas", "Fiat", "Honda"])
        self.txt_model = QtWidgets.QLineEdit()
        self.spn_ucret = QtWidgets.QSpinBox()
        self.spn_ucret.setRange(1000, 10000)
        self.spn_ucret.setValue(5000)
        self.cmb_durum = QtWidgets.QComboBox()
        self.cmb_durum.addItems(["Müsait", "Kirada", "Bakımda"])
        self.vbox1.addWidget(QtWidgets.QLabel("Plaka")); self.vbox1.addWidget(self.txt_plaka)
        self.vbox1.addWidget(QtWidgets.QLabel("Marka")); self.vbox1.addWidget(self.cmb_marka)
        self.vbox1.addWidget(QtWidgets.QLabel("Model")); self.vbox1.addWidget(self.txt_model)
        self.vbox1.addWidget(QtWidgets.QLabel("Günlük Ücret")); self.vbox1.addWidget(self.spn_ucret)
        self.vbox1.addWidget(QtWidgets.QLabel("Durum")); self.vbox1.addWidget(self.cmb_durum)
        self.btn_ekle = QtWidgets.QPushButton("Ekle")
        self.btn_ekle.setStyleSheet("background-color: #2ecc71; color: white; font-weight: bold; height: 30px;")
        self.btn_guncelle = QtWidgets.QPushButton("Güncelle")
        self.btn_guncelle.setStyleSheet("background-color: #3498db; color: white; font-weight: bold; height: 30px;")
        self.btn_sil = QtWidgets.QPushButton("Sil")
        self.btn_sil.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold; height: 30px;")
        self.vbox1.addWidget(self.btn_ekle); self.vbox1.addWidget(self.btn_guncelle); self.vbox1.addWidget(self.btn_sil)
        self.mainLayout.addWidget(self.groupBox, 0, 0)
        self.groupBox_2 = QtWidgets.QGroupBox("Kiralama İşlemleri")
        self.groupBox_2.setStyleSheet(self.groupBox.styleSheet())
        self.vbox2 = QtWidgets.QVBoxLayout(self.groupBox_2)
        
        self.txt_musteri = QtWidgets.QLineEdit()
        self.date_giris = QtWidgets.QDateEdit(); self.date_giris.setCalendarPopup(True); self.date_giris.setDate(QDate.currentDate())
        self.date_cikis = QtWidgets.QDateEdit(); self.date_cikis.setCalendarPopup(True); self.date_cikis.setDate(QDate.currentDate().addDays(1))
        self.lbl_tutar = QtWidgets.QLabel("Toplam: 0 TL")
        self.lbl_tutar.setStyleSheet("font-size: 14pt; font-weight: bold; color: yellow;")
        
        self.vbox2.addWidget(QtWidgets.QLabel("Müşteri Adı")); self.vbox2.addWidget(self.txt_musteri)
        self.vbox2.addWidget(QtWidgets.QLabel("Giriş Tarihi")); self.vbox2.addWidget(self.date_giris)
        self.vbox2.addWidget(QtWidgets.QLabel("Çıkış Tarihi")); self.vbox2.addWidget(self.date_cikis)
        self.vbox2.addWidget(self.lbl_tutar)
    
        self.btn_kiralama_yap = QtWidgets.QPushButton("Kiralama Başlat"); self.vbox2.addWidget(self.btn_kiralama_yap)
        self.btn_iade_et = QtWidgets.QPushButton("Aracı İade Et"); self.vbox2.addWidget(self.btn_iade_et)
        self.mainLayout.addWidget(self.groupBox_2, 1, 0)
        self.rightLayout = QtWidgets.QVBoxLayout()
        self.searchHBox = QtWidgets.QHBoxLayout()
        self.txt_arama = QtWidgets.QLineEdit(); self.txt_arama.setPlaceholderText("Plaka Ara...")
        self.cmb_arama_filtre = QtWidgets.QComboBox(); self.cmb_arama_filtre.addItems(["Tümü", "Kirada Olanlar", "Müsait Olanlar", "Bakımda Olanlar"])
        self.btn_ara = QtWidgets.QPushButton("Ara")
        
        self.searchHBox.addWidget(self.txt_arama); self.searchHBox.addWidget(self.cmb_arama_filtre); self.searchHBox.addWidget(self.btn_ara)
        self.rightLayout.addLayout(self.searchHBox)

        self.tbl_araclar = QtWidgets.QTableWidget()
        self.tbl_araclar.setColumnCount(6)
        self.tbl_araclar.setHorizontalHeaderLabels(["Plaka", "Marka", "Model", "Ücret", "Durum", "Müşteri / İşlem"])
        self.tbl_araclar.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tbl_araclar.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.rightLayout.addWidget(self.tbl_araclar)
        
        self.btn_dosya_kaydet = QtWidgets.QPushButton("VERİLERİ KAYDET")
        self.btn_dosya_kaydet.setStyleSheet("background-color: #2ecc71; color: white; font-weight: bold; height: 40px;")
        self.rightLayout.addWidget(self.btn_dosya_kaydet)
        
        self.mainLayout.addLayout(self.rightLayout, 0, 1, 2, 1)
        self.mainLayout.setColumnStretch(1, 1) 

        self.btn_ekle.clicked.connect(self.arac_ekle)
        self.btn_sil.clicked.connect(self.arac_sil)
        self.btn_guncelle.clicked.connect(self.arac_guncelle)
        self.btn_kiralama_yap.clicked.connect(self.kiralama_islemini_tamamla)
        self.btn_iade_et.clicked.connect(self.iade_islemini_tamamla)
        self.btn_ara.clicked.connect(self.gelismis_arama_yap)
        self.txt_arama.textChanged.connect(self.gelismis_arama_yap)
        self.btn_dosya_kaydet.clicked.connect(self.verileri_dosyaya_kaydet)
        
        self.date_giris.dateChanged.connect(self.fiyat_hesapla)
        self.date_cikis.dateChanged.connect(self.fiyat_hesapla)
        self.spn_ucret.valueChanged.connect(self.fiyat_hesapla)
        self.tbl_araclar.clicked.connect(self.satir_secildi)
        self.verileri_dosyadan_yukle()

    def verileri_dosyaya_kaydet(self):
        try:
            tum_veriler = []
            for i in range(self.tbl_araclar.rowCount()):
                arac = {
                    "plaka": self.tbl_araclar.item(i, 0).text(),
                    "marka": self.tbl_araclar.item(i, 1).text(),
                    "model": self.tbl_araclar.item(i, 2).text(),
                    "ucret": self.tbl_araclar.item(i, 3).text(),
                    "durum": self.tbl_araclar.item(i, 4).text(),
                    "islem": self.tbl_araclar.item(i, 5).text()
                }
                tum_veriler.append(arac)
            with open("araclar.json", "w", encoding="utf-8") as dosya:
                json.dump(tum_veriler, dosya, ensure_ascii=False, indent=4)
            QMessageBox.information(self, "Başarılı", "Veriler kaydedildi.")
        except Exception as e:
            QMessageBox.critical(self, "Hata", f"Kaydetme hatası: {e}")

    def verileri_dosyadan_yukle(self):
        if not os.path.exists("araclar.json"): return
        try:
            with open("araclar.json", "r", encoding="utf-8") as dosya:
                veriler = json.load(dosya)
            self.tbl_araclar.setRowCount(0)
            for arac in veriler:
                self.satir_ekle(arac["plaka"], arac["marka"], arac["model"], arac["ucret"], arac["durum"], arac["islem"])
        except: pass

    def arac_ekle(self):
        if not self.txt_plaka.text(): return
        self.satir_ekle(self.txt_plaka.text(), self.cmb_marka.currentText(), self.txt_model.text(), 
                        f"{self.spn_ucret.value()} TL", self.cmb_durum.currentText(), "-")
        QMessageBox.information(self, "Bilgi", "Araç eklendi.")

    def satir_ekle(self, plaka, marka, model, ucret, durum, islem):
        row = self.tbl_araclar.rowCount()
        self.tbl_araclar.insertRow(row)
        self.tbl_araclar.setItem(row, 0, QTableWidgetItem(plaka))
        self.tbl_araclar.setItem(row, 1, QTableWidgetItem(marka))
        self.tbl_araclar.setItem(row, 2, QTableWidgetItem(model))
        self.tbl_araclar.setItem(row, 3, QTableWidgetItem(ucret))
        self.tbl_araclar.setItem(row, 4, QTableWidgetItem(durum))
        self.tbl_araclar.setItem(row, 5, QTableWidgetItem(islem))

    def satir_secildi(self):
        row = self.tbl_araclar.currentRow()
        if row >= 0:
            self.txt_plaka.setText(self.tbl_araclar.item(row, 0).text())
            self.cmb_marka.setCurrentText(self.tbl_araclar.item(row, 1).text())
            self.txt_model.setText(self.tbl_araclar.item(row, 2).text())
            ucret = self.tbl_araclar.item(row, 3).text().replace(" TL", "").strip()
            if ucret.isdigit(): self.spn_ucret.setValue(int(ucret))
            self.cmb_durum.setCurrentText(self.tbl_araclar.item(row, 4).text())

    def arac_guncelle(self):
        row = self.tbl_araclar.currentRow()
        if row == -1: return
        self.tbl_araclar.setItem(row, 0, QTableWidgetItem(self.txt_plaka.text()))
        self.tbl_araclar.setItem(row, 1, QTableWidgetItem(self.cmb_marka.currentText()))
        self.tbl_araclar.setItem(row, 2, QTableWidgetItem(self.txt_model.text()))
        self.tbl_araclar.setItem(row, 3, QTableWidgetItem(f"{self.spn_ucret.value()} TL"))
        self.tbl_araclar.setItem(row, 4, QTableWidgetItem(self.cmb_durum.currentText()))
        QMessageBox.information(self, "Bilgi", "Güncellendi.")

    def kiralama_islemini_tamamla(self):
        row = self.tbl_araclar.currentRow()
        if row == -1: return
        if self.tbl_araclar.item(row, 4).text() != "Müsait":
            QMessageBox.warning(self, "Hata", "Araç müsait değil!")
            return
        if self.date_giris.date()>=self.date_cikis.date():
            QMessageBox.warning(self,"TARİH HATASI ","Çıkış Tarihi Giriş Tarihinden Sonra olmalı!")
            return
        musteri = self.txt_musteri.text()
        tutar = self.fiyat_hesapla()
        if musteri:
            self.tbl_araclar.setItem(row, 4, QTableWidgetItem("Kirada"))
            self.tbl_araclar.setItem(row, 5, QTableWidgetItem(f"{musteri} ({tutar} TL)"))
            QMessageBox.information(self, "Başarılı", "Kiralandı.")

    def iade_islemini_tamamla(self):
        row = self.tbl_araclar.currentRow()
        if row != -1 and self.tbl_araclar.item(row, 4).text() == "Kirada":
            self.tbl_araclar.setItem(row, 4, QTableWidgetItem("Müsait"))
            self.tbl_araclar.setItem(row, 5, QTableWidgetItem("İade Alındı"))
            QMessageBox.information(self, "Bilgi", "İade alındı.")

    def gelismis_arama_yap(self):
        aranan = self.txt_arama.text().lower()
        filtre = self.cmb_arama_filtre.currentText()
        for i in range(self.tbl_araclar.rowCount()):
            plaka = self.tbl_araclar.item(i, 0).text().lower()
            durum = self.tbl_araclar.item(i, 4).text()
            goster = aranan in plaka
            if "Kirada" in filtre and durum != "Kirada": goster = False
            elif "Müsait" in filtre and durum != "Müsait": goster = False
            elif "Bakımda" in filtre and durum != "Bakımda": goster = False
            self.tbl_araclar.setRowHidden(i, not goster)

    def arac_sil(self):
        row = self.tbl_araclar.currentRow()
        if row != -1: self.tbl_araclar.removeRow(row)

    def fiyat_hesapla(self):
        gun = self.date_giris.date().daysTo(self.date_cikis.date())
        if gun < 0: gun = 0
        tutar = gun * self.spn_ucret.value()
        self.lbl_tutar.setText(f"Toplam: {tutar} TL")
        return tutar

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = AnaUygulama()
    pencere.show()
    sys.exit(app.exec_())