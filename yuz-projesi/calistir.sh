#!/bin/bash

# UTF-8 desteği
export LANG=en_US.UTF-8

echo ""
echo "====================================="
echo "   Monkey Pose Mimic (macOS)"
echo "====================================="
echo ""

# Python 3 kontrolü (Mac'te genellikle 'python3' komutu kullanılır)
if ! command -v python3.12 &> /dev/null
then
    echo "[HATA] Python 3 bulunamadı!"
    echo "Lütfen https://www.python.org/ adresinden Python kurun."
    exit 1
fi

echo "[OK] Python bulundu."
python3.12 --version
echo ""

# Gerekli kütüphanelerin kontrolü ve kurulumu
echo "[KONTROL] Kütüphaneler kontrol ediliyor..."
python3.12 -m pip install --upgrade pip > /dev/null

# MediaPipe, OpenCV, PyQt5 ve Numpy kurulumu
python3.12 -m pip install opencv-python mediapipe PyQt5 numpy

if [ $? -ne 0 ]; then
    echo "[HATA] Kütüphaneler yüklenemedi!"
    exit 1
fi

echo "[OK] Kütüphaneler hazır."
echo ""

echo "[BAŞLATILIYOR] Uygulama başlatılıyor..."
echo ""

# Ana dosyayı çalıştır
python3.12 main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "[HATA] Uygulama hatayla kapandı!"
fi