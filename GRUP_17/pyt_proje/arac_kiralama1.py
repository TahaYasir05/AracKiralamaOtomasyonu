from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1017, 823)
        MainWindow.setStyleSheet("QMainWindow { background-color:#36454F; }")
        
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        
        self.mainLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.mainLayout.setObjectName("mainLayout")

        self.groupBox = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox.setStyleSheet("QGroupBox { color: white; border: 1px solid #A9A9A9; border-radius: 5px; margin-top: 10px; } "
                                   "QGroupBox::title { subcontrol-origin: margin; subcontrol-position: top left; left: 10px; padding: 0 5px; color: white; } "
                                   "QLabel { color: white; }")
        self.groupBox.setObjectName("groupBox")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.groupBox)
        self.label = QtWidgets.QLabel(self.groupBox); self.label.setText("Plaka")
        self.verticalLayout_2.addWidget(self.label)
        self.txt_plaka = QtWidgets.QLineEdit(self.groupBox)
        self.verticalLayout_2.addWidget(self.txt_plaka)
        self.label_2 = QtWidgets.QLabel(self.groupBox); self.label_2.setText("Marka")
        self.verticalLayout_2.addWidget(self.label_2)
        self.cmb_marka = QtWidgets.QComboBox(self.groupBox)
        self.cmb_marka.addItems(["BMW", "Mercedes", "Alfa Romeo", "Toyota", "Tofas", "Fiat", "Honda"])
        self.verticalLayout_2.addWidget(self.cmb_marka)
        self.label_3 = QtWidgets.QLabel(self.groupBox); self.label_3.setText("Model")
        self.verticalLayout_2.addWidget(self.label_3)
        self.txt_model = QtWidgets.QLineEdit(self.groupBox)
        self.verticalLayout_2.addWidget(self.txt_model)
        self.label_4 = QtWidgets.QLabel(self.groupBox); self.label_4.setText("Günlük Ücret")
        self.verticalLayout_2.addWidget(self.label_4)
        self.spn_ucret = QtWidgets.QSpinBox(self.groupBox)
        self.spn_ucret.setRange(1000, 10000); self.spn_ucret.setValue(5000)
        self.verticalLayout_2.addWidget(self.spn_ucret)
        self.label_5 = QtWidgets.QLabel(self.groupBox); self.label_5.setText("Durum")
        self.verticalLayout_2.addWidget(self.label_5)
        self.cmb_durum = QtWidgets.QComboBox(self.groupBox)
        self.cmb_durum.addItems(["Müsait", "Kirada", "Bakımda"])
        self.verticalLayout_2.addWidget(self.cmb_durum)
        self.btn_ekle = QtWidgets.QPushButton(self.groupBox)
        self.btn_ekle.setStyleSheet("background-color: #2ecc71; color: white; font-weight: bold;")
        self.btn_ekle.setText("Ekle")
        self.verticalLayout_2.addWidget(self.btn_ekle)
        self.btn_guncelle = QtWidgets.QPushButton(self.groupBox)
        self.btn_guncelle.setStyleSheet("background-color: #3498db; color: white; font-weight: bold;")
        self.btn_guncelle.setText("Güncelle")
        self.verticalLayout_2.addWidget(self.btn_guncelle)
        self.btn_sil = QtWidgets.QPushButton(self.groupBox)
        self.btn_sil.setStyleSheet("background-color: #e74c3c; color: white; font-weight: bold;")
        self.btn_sil.setText("Sil")
        self.verticalLayout_2.addWidget(self.btn_sil)
      
        self.mainLayout.addWidget(self.groupBox, 0, 0)

      
        self.groupBox_2 = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox_2.setStyleSheet(self.groupBox.styleSheet())
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.groupBox_2)
        self.label_6 = QtWidgets.QLabel(self.groupBox_2); self.label_6.setText("Müşteri Adı")
        self.verticalLayout_3.addWidget(self.label_6)
        self.txt_musteri = QtWidgets.QLineEdit(self.groupBox_2)
        self.verticalLayout_3.addWidget(self.txt_musteri)
        self.label_7 = QtWidgets.QLabel(self.groupBox_2); self.label_7.setText("Giriş Tarihi")
        self.verticalLayout_3.addWidget(self.label_7)
        self.date_baslangic = QtWidgets.QDateEdit(self.groupBox_2); self.date_baslangic.setCalendarPopup(True)
        self.verticalLayout_3.addWidget(self.date_baslangic)
        self.label_8 = QtWidgets.QLabel(self.groupBox_2); self.label_8.setText("Çıkış Tarihi")
        self.verticalLayout_3.addWidget(self.label_8)
        self.date_bitis = QtWidgets.QDateEdit(self.groupBox_2); self.date_bitis.setCalendarPopup(True)
        self.verticalLayout_3.addWidget(self.date_bitis)
        self.lbl_toplam_tutar = QtWidgets.QLabel(self.groupBox_2)
        font = QtGui.QFont(); font.setPointSize(12); font.setBold(True)
        self.lbl_toplam_tutar.setFont(font); self.lbl_toplam_tutar.setText("Toplam Tutar 0 TL")
        self.verticalLayout_3.addWidget(self.lbl_toplam_tutar)
        self.btn_kirala = QtWidgets.QPushButton(self.groupBox_2); self.btn_kirala.setText("Kiralama Başlat")
        self.verticalLayout_3.addWidget(self.btn_kirala)
        self.btn_iade = QtWidgets.QPushButton(self.groupBox_2); self.btn_iade.setText("Aracı İade Et")
        self.verticalLayout_3.addWidget(self.btn_iade)
        
        self.mainLayout.addWidget(self.groupBox_2, 1, 0)

    
        self.groupBox_3 = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox_3.setStyleSheet(self.groupBox.styleSheet())
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.groupBox_3)
        self.txt_arama = QtWidgets.QLineEdit(self.groupBox_3)
        self.verticalLayout_4.addWidget(self.txt_arama)
        self.cmb_filtre = QtWidgets.QComboBox(self.groupBox_3)
        self.cmb_filtre.addItems(["Kirada Olanlar", "Müsait", "Tümü"])
        self.verticalLayout_4.addWidget(self.cmb_filtre)
        self.btn_ara = QtWidgets.QPushButton(self.groupBox_3); self.btn_ara.setText("Ara")
        self.verticalLayout_4.addWidget(self.btn_ara)
        
       
        self.mainLayout.addWidget(self.groupBox_3, 0, 1)

        self.tbl_araclar = QtWidgets.QTableWidget(self.centralwidget)
        self.tbl_araclar.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tbl_araclar.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tbl_araclar.setColumnCount(6)
        self.tbl_araclar.setHorizontalHeaderLabels(["Plaka", "Marka", "Model", "Ücret", "Durum", "Müşteri"])
 
        self.mainLayout.addWidget(self.tbl_araclar, 1, 1)
    
        self.groupBox_4 = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox_4.setStyleSheet(self.groupBox.styleSheet())
        self.verticalLayout_6 = QtWidgets.QVBoxLayout(self.groupBox_4)
        self.lbl_durum = QtWidgets.QLabel(self.groupBox_4); self.lbl_durum.setText("Sistem Hazır")
        self.verticalLayout_6.addWidget(self.lbl_durum)
        self.btn_dosya_kaydet = QtWidgets.QPushButton(self.groupBox_4)
        self.btn_dosya_kaydet.setStyleSheet("background-color: #2ecc71; color: white; font-weight: bold;")
        self.btn_dosya_kaydet.setText("Verileri Kaydet")
        self.verticalLayout_6.addWidget(self.btn_dosya_kaydet)
        self.mainLayout.addWidget(self.groupBox_4, 2, 1)
        self.mainLayout.setColumnStretch(0, 1)
        self.mainLayout.setColumnStretch(1, 2)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Araç Kiralama Otomasyonu"))
        self.groupBox.setTitle(_translate("MainWindow", "Araç Bilgileri"))
        self.groupBox_2.setTitle(_translate("MainWindow", "Kiralama İşlemleri"))
        self.groupBox_3.setTitle(_translate("MainWindow", "Arama"))
        self.groupBox_4.setTitle(_translate("MainWindow", "Kayıt"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())