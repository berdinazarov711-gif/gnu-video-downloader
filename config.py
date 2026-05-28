#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Configuration file for GNU Video Downloader
Author: Berdi Nazarov
License: GPL 3.0
"""

from pathlib import Path

# Application Settings
APP_NAME = "GNU Video Downloader"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Berdi Nazarov"
APP_LICENSE = "GPL 3.0"
APP_DESCRIPTION = "Free & Open Source Video Downloader"

# Default Paths
DEFAULT_DOWNLOAD_DIR = str(Path.home() / "Videos")
CONFIG_DIR = str(Path.home() / ".config" / "gnu-video-downloader")
LOG_DIR = str(Path.home() / ".local" / "share" / "gnu-video-downloader" / "logs")

# Download Settings
DEFAULT_FORMAT = "mp4"
DEFAULT_QUALITY = "720p"
DEFAULT_AUDIO_FORMAT = "mp3"

SUPPORTED_FORMATS = ["mp4", "webm", "m4a", "mp3", "wav"]
SUPPORTED_QUALITIES = ["1080p", "720p", "480p", "360p", "Best", "Worst"]

# UI Settings
WINDOW_WIDTH = 700
WINDOW_HEIGHT = 600
WINDOW_TITLE = f"{APP_NAME} v{APP_VERSION}"

# Performance
MAX_CONCURRENT_DOWNLOADS = 1
CONNECTION_TIMEOUT = 30
SOCKET_TIMEOUT = 30

# FFmpeg Settings
USE_FFMPEG = True
FFMPEG_LOGLEVEL = "error"

# Logging
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Features
ENABLE_PLAYLIST_SUPPORT = True
ENABLE_SUBTITLE_DOWNLOAD = False
ENABLE_THUMBNAIL_DOWNLOAD = False
