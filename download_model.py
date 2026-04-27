#!/usr/bin/env python3
"""
Download the MediaPipe hand_landmarker.task model file.
This is required to run animal_gesture.py with the MediaPipe Tasks API.
"""

import os
import sys
import urllib.request
from pathlib import Path

# Official MediaPipe model URLs (try multiple locations)
MODEL_URLS = [
    "https://storage.googleapis.com/download.tensorflow.org/models/mediapipe/vision/hand_landmarker.task",
    "https://storage.googleapis.com/mediapipe-assets/hand_landmarker.task",
    "https://raw.githubusercontent.com/google-ai-edge/mediapipe/main/mediapipe/tasks/testdata/vision/hand_landmarker.task",
]
MODEL_NAME = "hand_landmarker.task"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(SCRIPT_DIR, MODEL_NAME)

def download_model():
    """Download the hand_landmarker.task model file."""
    if os.path.isfile(MODEL_PATH):
        print(f"[OK] Model file already exists: {MODEL_PATH}")
        return True
    
    for model_url in MODEL_URLS:
        print(f"Downloading model from: {model_url}")
        print(f"Saving to: {MODEL_PATH}")
        print()
        
        try:
            def progress_hook(block_num, block_size, total_size):
                downloaded = block_num * block_size
                if total_size > 0:
                    percent = min(100, int(100 * downloaded / total_size))
                    bar_length = 50
                    filled = int(bar_length * percent / 100)
                    bar = '#' * filled + '-' * (bar_length - filled)
                    print(f"\r[{bar}] {percent}%", end='', flush=True)
            
            urllib.request.urlretrieve(model_url, MODEL_PATH, progress_hook)
            print("\n\n[SUCCESS] Model downloaded successfully!")
            return True
            
        except Exception as e:
            print(f"\nFailed: {e}")
            print(f"Trying next URL...\n")
            if os.path.isfile(MODEL_PATH):
                os.remove(MODEL_PATH)
            continue
    
    print("\n[ERROR] Could not download model from any source.")
    print("\nDownload manually from:")
    print("  https://developers.google.com/mediapipe/solutions/vision/hand_landmarker")
    print(f"\nAnd place the file as: {MODEL_PATH}")
    return False

if __name__ == "__main__":
    print("="*70)
    print("MediaPipe Hand Landmarker Model Downloader")
    print("="*70)
    print()
    
    success = download_model()
    sys.exit(0 if success else 1)
