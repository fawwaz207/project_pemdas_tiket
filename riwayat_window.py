# riwayat_window.py
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QScrollArea, QFrame
from data_manage import get_riwayat, get_theme

class RiwayatWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Riwayat Pemesanan")
        self.setFixedSize(480, 640)
        self.theme = get_theme()
        self.init_ui()

    def init_ui(self):
        t = self.theme
        self.setStyleSheet(f"background:{t['primary']};")
        layout = QVBoxLayout()
        header = QLabel("Riwayat Pemesanan")
        header.setStyleSheet("font-size:14pt; color:white; font-weight:bold;")
        layout.addWidget(header)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QFrame()
        v = QVBoxLayout()
        riw = get_riwayat()
        if not riw:
            lbl = QLabel("Belum ada pemesanan.")
            lbl.setStyleSheet("color:white;")
            v.addWidget(lbl)
        else:
            for tkt in reversed(riw):
                card = QFrame()
                card.setStyleSheet("background:white; border-radius:6px; color:black;")
                card.setFixedHeight(120)
                c_layout = QVBoxLayout()
                c_layout.addWidget(QLabel(f"🎬 {tkt.get('judul')}"))
                c_layout.addWidget(QLabel(f"Studio: {tkt.get('studio')} | Jam: {tkt.get('jam')}"))
                c_layout.addWidget(QLabel(f"Kursi: {', '.join(tkt.get('kursi', []))} | Total: Rp {tkt.get('total')}"))
                card.setLayout(c_layout)
                v.addWidget(card)
        container.setLayout(v)
        scroll.setWidget(container)
        layout.addWidget(scroll)
        self.setLayout(layout)
