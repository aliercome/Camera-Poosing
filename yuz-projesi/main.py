import sys
import cv2
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QLabel
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QImage, QPixmap
from pose_detector import PoseDetector

class MonkeyPoseApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Maymun Poz Taklitçisi")
        self.setGeometry(100, 100, 1100, 600)
        self.setStyleSheet("""
            QMainWindow { background-color: #2b2b2b; } 
            QLabel { border: 2px solid #444; border-radius: 10px; background-color: #1e1e1e; color: white; }
        """)
        
        # Kamera ve Dedektör kurulumu
        self.camera = cv2.VideoCapture(0)
        self.pose_detector = PoseDetector()
        self.monkey_images = self._load_monkey_images()
        self.current_pose = "default"
        
        self._setup_ui()
        
        # Zamanlayıcı (30ms'de bir ekranı günceller)
        self.timer = QTimer()
        self.timer.timeout.connect(self._update_frame)
        self.timer.start(30)
    
    def _setup_ui(self):
        """Arayüz bileşenlerini oluşturur"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Sol Taraf: Kamera Görüntüsü
        self.camera_label = QLabel()
        self.camera_label.setFixedSize(640, 480)
        self.camera_label.setScaledContents(True)
        
        # Sağ Taraf: Maymun Paneli
        right_panel = QVBoxLayout()
        self.monkey_label = QLabel()
        self.monkey_label.setFixedSize(400, 400)
        self.monkey_label.setScaledContents(True)
        
        self.status_label = QLabel("Hazır")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("border: none; font-size: 22px; font-weight: bold; color: #4CAF50;")
        
        right_panel.addWidget(self.monkey_label)
        right_panel.addWidget(self.status_label)
        
        main_layout.addWidget(self.camera_label)
        main_layout.addLayout(right_panel)
        
        # Başlangıç resmi
        self._update_monkey_image("default")

    def _load_monkey_images(self):
        """Assets klasöründeki JPG dosyalarını yükler"""
        assets = Path("assets")
        # Tüm dosyalar .jpg olarak ayarlandı
        files = {
            "default": "default_pose.jpg",
            "raising_hand": "raising_hand_pose.jpg",
            "shocking": "shocking_pose.jpg",
            "thinking": "thinking_pose.jpg",
            "smiling": "monkey_smiling.jpg",
            "tongue_out": "monkey_tongue_out.jpg",
            "nah_gesture": "monkey_nah_gesture.jpg",
            "hands_on_head": "hands_on_head.jpg"
        }
        images = {}
        for pose, name in files.items():
            path = assets / name
            if path.exists():
                images[pose] = str(path)
            else:
                print(f"Uyarı: {path} bulunamadı!")
                images[pose] = None
        return images

    def _update_frame(self):
        """Kameradan görüntü alır ve işler"""
        ret, frame = self.camera.read()
        if not ret:
            return
            
        frame = cv2.flip(frame, 1) # Görüntüyü aynala
        processed, pose_name = self.pose_detector.detect_pose(frame)
        
        # OpenCV (BGR) görüntüsünü Qt (RGB) formatına çevir
        rgb = cv2.cvtColor(processed, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        bytes_per_line = ch * w
        qt_img = QImage(rgb.data, w, h, bytes_per_line, QImage.Format_RGB888)
        self.camera_label.setPixmap(QPixmap.fromImage(qt_img))
        
        # Eğer poz değiştiyse resmi güncelle
        if pose_name != self.current_pose:
            self.current_pose = pose_name
            self._update_monkey_image(pose_name)

    def _update_monkey_image(self, pose):
        """Maymun resmini ve durum yazısını değiştirir"""
        path = self.monkey_images.get(pose)
        if path:
            self.monkey_label.setPixmap(QPixmap(path))
        
        status_names = {
            "default": "Normal",
            "raising_hand": "El Havada!",
            "shocking": "Oha!",
            "thinking": "Hmm...",
            "smiling": "Hehe!",
            "tongue_out": "Mehh!",
            "nah_gesture": "NAH!",
            "hands_on_head": "AMANN TANRIM!"
        }
        self.status_label.setText(status_names.get(pose, "Bilinmiyor"))

    def closeEvent(self, event):
        """Uygulama kapanırken kaynakları serbest bırakır"""
        self.camera.release()
        self.pose_detector.release()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MonkeyPoseApp()
    win.show()
    sys.exit(app.exec_())
