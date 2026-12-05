"""Copy the finished front page to /output/entry.png (stdlib only).

The image is drawn by draw.py in the build folder and committed here as
entry.png; this program only copies it, so both runs write identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"), "/output/entry.png")
