#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Core Video Downloader Module
Author: Berdi Nazarov
License: GPL 3.0
"""

import os
import subprocess
from pathlib import Path
from datetime import datetime


class VideoDownloader:
    """Core video downloader using yt-dlp"""
    
    def __init__(self):
        """Initialize downloader"""
        self.yt_dlp_path = "yt-dlp"
    
    def download(self, url, output_path, video_format="mp4", quality="720p"):
        """
        Download video from URL
        
        Args:
            url (str): Video URL
            output_path (str): Where to save the video
            video_format (str): Output format (mp4, mp3, webm, etc)
            quality (str): Video quality (1080p, 720p, 480p, etc)
        
        Returns:
            str: Path to downloaded file or None if failed
        """
        try:
            # Ensure output directory exists
            Path(output_path).mkdir(parents=True, exist_ok=True)
            
            # Build yt-dlp command
            output_template = os.path.join(output_path, "%(title)s.%(ext)s")
            
            cmd = [
                self.yt_dlp_path,
                url,
                "-o", output_template,
            ]
            
            # Format handling
            if video_format.lower() == "mp3":
                cmd.extend(["-x", "--audio-format", "mp3"])
            elif video_format.lower() == "wav":
                cmd.extend(["-x", "--audio-format", "wav"])
            elif video_format.lower() == "m4a":
                cmd.extend(["-x", "--audio-format", "m4a"])
            else:
                # Video formats
                cmd.extend(["--remux-video", f"{video_format}/best"])
            
            # Quality handling
            if quality == "Best":
                cmd.extend(["-f", "best"])
            elif quality == "Worst":
                cmd.extend(["-f", "worst"])
            else:
                # Parse quality number
                quality_num = quality.replace("p", "")
                cmd.extend(["-f", f"best[height<={quality_num}]"])
            
            # Run download
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                return self.find_latest_file(output_path)
            else:
                print(f"Error: {result.stderr}")
                return None
        
        except Exception as e:
            print(f"Exception: {str(e)}")
            return None
    
    def find_latest_file(self, directory):
        """
        Find the most recently modified file in directory
        
        Args:
            directory (str): Directory path
        
        Returns:
            str: Path to latest file or None
        """
        try:
            files = list(Path(directory).glob("*"))
            if files:
                latest = max(files, key=lambda x: x.stat().st_mtime)
                return str(latest)
        except Exception as e:
            print(f"Error finding file: {str(e)}")
        
        return None
    
    def get_video_info(self, url):
        """
        Get video information without downloading
        
        Args:
            url (str): Video URL
        
        Returns:
            dict: Video information or None
        """
        try:
            cmd = [
                self.yt_dlp_path,
                url,
                "-j",  # JSON output
                "--no-warnings"
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                import json
                return json.loads(result.stdout)
            return None
        except Exception as e:
            print(f"Error: {str(e)}")
            return None


if __name__ == "__main__":
    # Test downloader
    downloader = VideoDownloader()
    print("✅ Downloader initialized successfully!")
