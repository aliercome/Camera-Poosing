#!/bin/bash

echo "Python 3 ile çalıştırılıyor..."
echo ""

# Python 3 yüklü mü kontrol et
if ! command -v python3 &> /dev/null
then
    echo "HATA: Python 3 bulunamadı!"
    echo ""
    echo "Lütfen Python yükleyin: https://www.python.org/downloads/macos/"
    echo ""
    exit 1
fi

# Mevcut Python sürümünü ekrana yazdır
python3 --version
echo "Python bulundu!"
echo ""

# Kütüphanelerin yüklü olup olmadığını kontrol et
echo "Kütüphaneler kontrol ediliyor..."
python3 -c "import mediapipe, cv2, PyQt5, numpy" > /dev/null 2>&1

if [ $? -ne 0 ]; then
    echo "Gerekli kütüphaneler eksik, yükleniyor..."
    python3 -m pip install opencv-python mediapipe PyQt5 numpy
    echo ""
else
    echo "Tüm kütüphaneler hazır."
fi

echo "Uygulama başlatılıyor..."
python3 main.py

# Windows'taki 'pause' komutu yerine kullanıcıdan bir tuş bekle
echo ""
read -p "Devam etmek için bir tuşa basın..."