
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTableWidget,
    QTableWidgetItem, QHeaderView
)

from PySide6.QtCore import Qt


class Dashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("RisenScan")
        self.resize(1050, 680)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(18)

        title = QLabel("RisenScan")
        title.setStyleSheet(
            "font-size: 30px; font-weight: bold;"
        )

        subtitle = QLabel(
            "Simple Network Reconnaissance"
        )

        layout.addWidget(title)
        layout.addWidget(subtitle)

        target_label = QLabel("TARGET HOST")

        self.target_input = QLineEdit()
        self.target_input.setPlaceholderText(
            "Enter an authorized IP or hostname"
        )

        layout.addWidget(target_label)
        layout.addWidget(self.target_input)

        profile_label = QLabel("SCAN PROFILE")

        self.profile = QComboBox()
        self.profile.addItems([
            "Host Discovery",
            "Common TCP Ports",
            "Service Detection"
        ])

        layout.addWidget(profile_label)
        layout.addWidget(self.profile)

        self.scan_button = QPushButton("START SCAN")
        self.scan_button.clicked.connect(
            self.start_scan
        )

        layout.addWidget(self.scan_button)

        self.status = QLabel("Status: Ready")
        layout.addWidget(self.status)

        results_label = QLabel("SCAN RESULTS")

        layout.addWidget(results_label)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels([
            "PORT", "STATE", "SERVICE"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        layout.addWidget(self.table)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #111827;
            }

            QWidget {
                color: #F9FAFB;
                font-size: 14px;
            }

            QLineEdit, QComboBox {
                background-color: #1F2937;
                border: 1px solid #374151;
                border-radius: 7px;
                padding: 12px;
            }

            QPushButton {
                background-color: #2563EB;
                border: none;
                border-radius: 7px;
                padding: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1D4ED8;
            }

            QTableWidget {
                background-color: #1F2937;
                border: 1px solid #374151;
                gridline-color: #374151;
            }

            QHeaderView::section {
                background-color: #273449;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)

    def start_scan(self):

        target = self.target_input.text().strip()

        if not target:
            self.status.setText(
                "Status: Please enter a target."
            )
            return

        self.status.setText(
            "Status: Interface ready. Scanner integration is next."
        )

