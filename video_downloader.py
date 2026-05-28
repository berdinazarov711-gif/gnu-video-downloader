#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
GNU Video Downloader - GUI Application
Author: Berdi Nazarov
License: GPL 3.0
Description: Modern GUI for downloading videos from YouTube and other sites
"""

import sys
import os
from pathlib import Path
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QComboBox, QFileDialog,
    QProgressBar, QTextEdit, QMessageBox, QSpinBox
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QIcon, QPixmap
from downloader import VideoDownloader


class DownloadThread(QThread):
    """Thread for downloading videos without freezing GUI"""
    progress = pyqtSignal(str)
    finished = pyqtSignal(bool, str)
    
    def __init__(self, url, output_path, video_format, quality):
        super().__init__()
        self.url = url
        self.output_path = output_path
        self.video_format = video_format
        self.quality = quality
        self.downloader = VideoDownloader()
    
    def run(self):
        try:
            self.progress.emit("🔍 Fetching video information...")
            result = self.downloader.download(
                self.url,
                self.output_path,
                self.video_format,
                self.quality
            )
            if result:
                self.finished.emit(True, f"✅ Download complete!\nFile: {result}")
            else:
                self.finished.emit(False, "❌ Download failed!")
        except Exception as e:
            self.finished.emit(False, f"❌ Error: {str(e)}")


class VideoDownloaderApp(QMainWindow):
    """Main GUI Application"""
    
    def __init__(self):
        super().__init__()
        self.download_thread = None
        self.init_ui()
        self.setWindowTitle("🎬 GNU Video Downloader")
        self.setGeometry(100, 100, 700, 600)
        self.setStyleSheet(self.get_stylesheet())
    
    def init_ui(self):
        """Initialize the user interface"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Title
        title = QLabel("🎬 GNU Video Downloader")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)
        
        subtitle = QLabel("Free & Open Source Video Downloader | GPL 3.0")
        subtitle_font = QFont()
        subtitle_font.setPointSize(9)
        subtitle_font.setItalic(True)
        subtitle.setFont(subtitle_font)
        layout.addWidget(subtitle)
        
        layout.addSpacing(10)
        
        # URL Input
        url_label = QLabel("📺 Video URL:")
        url_font = QFont()
        url_font.setBold(True)
        url_label.setFont(url_font)
        layout.addWidget(url_label)
        
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("Paste YouTube URL here...")
        self.url_input.setMinimumHeight(40)
        layout.addWidget(self.url_input)
        
        # Format & Quality Selection
        format_quality_layout = QHBoxLayout()
        
        format_label = QLabel("Format:")
        format_label.setFont(url_font)
        format_quality_layout.addWidget(format_label)
        
        self.format_combo = QComboBox()
        self.format_combo.addItems(["mp4", "mp3", "webm", "m4a", "wav"])
        self.format_combo.setMinimumHeight(35)
        format_quality_layout.addWidget(self.format_combo)
        
        format_quality_layout.addSpacing(20)
        
        quality_label = QLabel("Quality:")
        quality_label.setFont(url_font)
        format_quality_layout.addWidget(quality_label)
        
        self.quality_combo = QComboBox()
        self.quality_combo.addItems(["1080p", "720p", "480p", "360p", "Best", "Worst"])
        self.quality_combo.setCurrentText("720p")
        self.quality_combo.setMinimumHeight(35)
        format_quality_layout.addWidget(self.quality_combo)
        
        layout.addLayout(format_quality_layout)
        
        # Output Folder
        output_label = QLabel("📁 Save to:")
        output_label.setFont(url_font)
        layout.addWidget(output_label)
        
        output_layout = QHBoxLayout()
        self.output_path = QLineEdit()
        self.output_path.setText(str(Path.home() / "Videos"))
        self.output_path.setMinimumHeight(35)
        output_layout.addWidget(self.output_path)
        
        browse_btn = QPushButton("Browse...")
        browse_btn.setMinimumHeight(35)
        browse_btn.setMaximumWidth(100)
        browse_btn.clicked.connect(self.browse_folder)
        output_layout.addWidget(browse_btn)
        
        layout.addLayout(output_layout)
        
        layout.addSpacing(10)
        
        # Progress Bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setMinimumHeight(25)
        self.progress_bar.setVisible(False)
        layout.addWidget(self.progress_bar)
        
        # Status Text
        self.status_text = QTextEdit()
        self.status_text.setReadOnly(True)
        self.status_text.setMaximumHeight(150)
        self.status_text.setPlaceholderText("Status messages will appear here...")
        layout.addWidget(self.status_text)
        
        layout.addSpacing(10)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.download_btn = QPushButton("⬇️  Download")
        self.download_btn.setMinimumHeight(45)
        self.download_btn.setFont(QFont("Arial", 11, QFont.Bold))
        self.download_btn.setStyleSheet(
            "background-color: #4CAF50; color: white; border-radius: 5px; font-weight: bold;"
        )
        self.download_btn.clicked.connect(self.start_download)
        button_layout.addWidget(self.download_btn)
        
        clear_btn = QPushButton("🗑️  Clear")
        clear_btn.setMinimumHeight(45)
        clear_btn.setFont(QFont("Arial", 11, QFont.Bold))
        clear_btn.clicked.connect(self.clear_all)
        button_layout.addWidget(clear_btn)
        
        layout.addLayout(button_layout)
        
        layout.addStretch()
    
    def get_stylesheet(self):
        """Return custom stylesheet"""
        return """
        QMainWindow {
            background-color: #f5f5f5;
        }
        QLineEdit, QTextEdit {
            border: 2px solid #ddd;
            border-radius: 5px;
            padding: 5px;
            background-color: white;
            font-size: 11pt;
        }
        QLineEdit:focus, QTextEdit:focus {
            border: 2px solid #4CAF50;
        }
        QComboBox {
            border: 2px solid #ddd;
            border-radius: 5px;
            padding: 5px;
            background-color: white;
            font-size: 11pt;
        }
        QPushButton {
            border-radius: 5px;
            font-size: 11pt;
            padding: 10px;
            font-weight: bold;
        }
        QPushButton:hover {
            opacity: 0.9;
        }
        QProgressBar {
            border: 2px solid #ddd;
            border-radius: 5px;
            text-align: center;
            background-color: white;
        }
        QProgressBar::chunk {
            background-color: #4CAF50;
        }
        """
    
    def browse_folder(self):
        """Browse for output folder"""
        folder = QFileDialog.getExistingDirectory(self, "Select Output Folder")
        if folder:
            self.output_path.setText(folder)
    
    def start_download(self):
        """Start video download"""
        url = self.url_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, "Error", "❌ Please enter a video URL!")
            return
        
        if not url.startswith(("http://", "https://")):
            QMessageBox.warning(self, "Error", "❌ Invalid URL format!")
            return
        
        output_path = self.output_path.text()
        if not os.path.exists(output_path):
            try:
                os.makedirs(output_path)
            except Exception as e:
                QMessageBox.critical(self, "Error", f"❌ Cannot create folder: {str(e)}")
                return
        
        video_format = self.format_combo.currentText()
        quality = self.quality_combo.currentText()
        
        self.download_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(0)
        self.status_text.setText("🔍 Starting download...")
        
        self.download_thread = DownloadThread(url, output_path, video_format, quality)
        self.download_thread.progress.connect(self.update_status)
        self.download_thread.finished.connect(self.download_finished)
        self.download_thread.start()
    
    def update_status(self, message):
        """Update status text"""
        self.status_text.setText(message)
    
    def download_finished(self, success, message):
        """Handle download completion"""
        self.download_btn.setEnabled(True)
        self.progress_bar.setVisible(False)
        
        if success:
            QMessageBox.information(self, "Success", message)
            self.status_text.setText(message)
        else:
            QMessageBox.critical(self, "Error", message)
            self.status_text.setText(message)
    
    def clear_all(self):
        """Clear all inputs"""
        self.url_input.clear()
        self.status_text.clear()
        self.progress_bar.setValue(0)
        self.progress_bar.setVisible(False)


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    window = VideoDownloaderApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
