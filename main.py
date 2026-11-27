#!/usr/bin/env python3
"""Entry maker for make.fun competition.

Reads line.txt and writes its contents to entry.txt in the output directory.
Determinism: same input always produces identical output bytes.
"""
import os

# Read the entry line from the source file
with open("line.txt", "rb") as f:
    content = f.read()

# Determine output directory from environment, default to /output
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
# Create the output directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Construct the output file path
output_path = os.path.join(output_dir, "entry.txt")
# Write the content with explicit world-readable permissions (mode 0644)
with open(output_path, "wb") as f:
    f.write(content)
os.chmod(output_path, 0o644)