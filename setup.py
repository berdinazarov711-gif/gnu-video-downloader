#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from setuptools import setup, find_packages
from pathlib import Path

long_description = (Path(__file__).parent / "README.md").read_text(encoding="utf-8")

setup(
    name="gnu-video-downloader",
    version="1.0.0",
    author="Berdi Nazarov",
    author_email="berdinazarov711@gmail.com",
    description="Free & Open Source Video Downloader",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/berdinazarov711-gif/gnu-video-downloader",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        "Operating System :: POSIX :: Linux",
        "Environment :: X11 Applications :: Qt",
        "Intended Audience :: End Users/Desktop",
    ],
    python_requires=">=3.8",
    install_requires=[
        "yt-dlp>=2024.1.1",
        "PyQt5>=5.15.0",
        "requests>=2.28.0",
    ],
    entry_points={
        "console_scripts": [
            "gnu-video-downloader=video_downloader:main",
        ],
    },
    include_package_data=True,
)
