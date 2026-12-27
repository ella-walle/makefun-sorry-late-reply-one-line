#!/usr/bin/env python3
import os

output_path = "/output/entry.txt"
fallback_path = "./output/entry.txt"
excuse_text = "Sorry — I read this in the shower, answered it perfectly in my head, and my phone has been waiting for me to type it ever since."

try:
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(excuse_text)
except (IOError, PermissionError):
    with open(fallback_path, "w", encoding="utf-8") as f:
        f.write(excuse_text)