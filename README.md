# 🎬 GNU Video Downloader

**Free & Open Source Video Downloader** | GPL 3 License

> Download videos from YouTube, Instagram, TikTok and more! Fast, Simple, Beautiful UI.

---

## ✨ Features

✅ **YouTube Videos** - Download any YouTube video in seconds  
✅ **Multiple Formats** - MP4, MP3, WebM, etc.  
✅ **Quality Selection** - 360p, 480p, 720p, 1080p (if available)  
✅ **Playlist Support** - Download entire playlists!  
✅ **Beautiful GUI** - Modern, easy-to-use interface  
✅ **Progress Bar** - Real-time download progress  
✅ **Fast** - Optimized for low-end machines (like mine! 💪)  
✅ **Lightweight** - Works on Linux Mint XFCE perfectly  
✅ **Open Source** - GPL 3 License  

---

## 🎯 About This Project

Created by **Berdi Nazarov** from **Turkmenistan** 🇹🇲

- Using **Linux Mint XFCE** on Intel Celeron N3550 (6GB RAM)
- Powered by `yt-dlp` (the best video downloader tool!)
- Built with **PyQt5** for beautiful GUI
- Free and Open Source forever! ❤️

---

## 📋 Requirements

- **Python 3.8+**
- **Linux** (tested on Linux Mint XFCE)
- **yt-dlp** (will be installed automatically)
- **PyQt5** (GUI framework)
- **ffmpeg** (for format conversion)

---

## 🚀 Installation

### **Method 1: From Source (Recommended)**

```bash
# Clone the repository
git clone https://github.com/berdinazarov711-gif/gnu-video-downloader.git
cd gnu-video-downloader

# Install dependencies
sudo apt install python3-pyqt5 ffmpeg
pip3 install -r requirements.txt

# Run the application
python3 video_downloader.py
```

### **Method 2: .deb Package (Coming Soon!)**

```bash
dpkg -i gnu-video-downloader.deb
gnu-video-downloader
```

---

## 💻 Usage

### **GUI Mode** (Easy!)

```bash
python3 video_downloader.py
```

Then:
1. Paste video URL
2. Choose format & quality
3. Click **Download**
4. Done! ✨

### **CLI Mode** (For power users)

```bash
python3 downloader.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -f mp4 -q 720
```

---

## 📁 Project Structure

```
gnu-video-downloader/
├── README.md                 # This file
├── LICENSE                   # GPL 3 License
├── requirements.txt          # Python dependencies
├── setup.py                  # For packaging
├── video_downloader.py       # Main GUI application
├── downloader.py             # Core downloader logic
├── gui.py                    # PyQt5 GUI components
├── config.py                 # Configuration
├── .gitignore               # Git ignore patterns
└── debian/                   # Debian packaging
    ├── control
    ├── changelog
    └── rules
```

---

## 🎨 GUI Preview

```
┌─────────────────────────────────────────────┐
│  🎬 GNU Video Downloader                    │
├─────────────────────────────────────────────┤
│                                             │
│  Video URL:                                 │
│  [________________________________________] │
│                                             │
│  Format:  [MP4 ▼]  Quality: [720p ▼]       │
│                                             │
│  Output Folder:                             │
│  [________________________________________] │
│                    [Browse]                 │
│                                             │
│  ┌─────────────────────────────────────┐   │
│  │ [Download]  [Cancel]  [Settings]    │   │
│  └─────────────────────────────────────┘   │
│                                             │
│  Download Progress:                         │
│  ████████████░░░░░░░░░░░░░░░░ 45%          │
│                                             │
│  Status: Downloading... (2.5 MB/s)         │
│                                             │
└─────────────────────────────────────────────┘
```

---

## 🔧 Configuration

Edit `config.py` to customize:

```python
# Default download directory
DEFAULT_DOWNLOAD_DIR = "~/Videos"

# Default format
DEFAULT_FORMAT = "mp4"

# Default quality
DEFAULT_QUALITY = "720p"

# Max concurrent downloads
MAX_DOWNLOADS = 3
```

---

## 🐛 Troubleshooting

### **"yt-dlp not found"**
```bash
pip3 install yt-dlp --upgrade
```

### **"ffmpeg not found"**
```bash
sudo apt install ffmpeg
```

### **"Permission denied"**
```bash
chmod +x video_downloader.py
```

### **"No module named PyQt5"**
```bash
sudo apt install python3-pyqt5
```

---

## 📊 Supported Websites

✅ YouTube  
✅ Instagram  
✅ TikTok  
✅ Facebook  
✅ Twitter/X  
✅ Reddit  
✅ Vimeo  
✅ DailyMotion  
✅ And 1000+ more! (thanks to yt-dlp)

---

## 📝 License

This project is licensed under the **GNU General Public License v3.0**

See [LICENSE](LICENSE) file for details.

**What this means:**
- ✅ Free to use, modify, distribute
- ✅ Must keep source code open
- ✅ Must mention GPL 3 license
- ✅ Can't use for proprietary software

---

## 🤝 Contributing

Contributions are welcome! 🎉

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 🙏 Thanks

- **yt-dlp** - For the powerful downloader
- **PyQt5** - For the beautiful GUI
- **ffmpeg** - For format conversion
- **You** - For using this project! ❤️

---

## 📧 Contact & Support

- 👨‍💻 GitHub: [@berdinazarov711-gif](https://github.com/berdinazarov711-gif)
- 🌍 Location: Turkmenistan 🇹🇲
- 📝 Issues: [GitHub Issues](https://github.com/berdinazarov711-gif/gnu-video-downloader/issues)

---

## 🎊 A Little Note

This project started as a simple idea from a 17-year-old in Turkmenistan with:
- Limited internet (50-100 MB/month)
- Low-end laptop (Intel Celeron N3550, 6GB RAM)
- Big dreams! 🚀

If you're reading this and you also think your hardware is "too old" - **STOP!** Your determination matters more than your hardware. Build amazing things anyway! 💪

---

**Made with ❤️ by Berdi Nazarov**

**Last Updated:** May 28, 2026  
**Status:** 🟢 Active Development
