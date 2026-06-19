# -*- coding: utf-8 -*-
from PIL import Image
import os
import glob

def process_image(src_path, dest_path):
    try:
        with Image.open(src_path) as img:
            # Convert to RGBA to preserve transparency if any
            img = img.convert("RGBA")
            
            width, height = img.size
            
            # Determine crop box for center-square 1:1 aspect ratio
            size = min(width, height)
            left = (width - size) // 2
            top = (height - size) // 2
            right = left + size
            bottom = top + size
            
            # Crop to square
            cropped = img.crop((left, top, right, bottom))
            
            # Resize using high quality filter (LANCZOS)
            resized = cropped.resize((600, 600), Image.Resampling.LANCZOS)
            
            # Save optimized PNG
            resized.save(dest_path, "PNG", optimize=True)
            print(f"Successfully processed {src_path} -> {dest_path} (size: {os.path.getsize(dest_path) // 1024} KB)")
    except Exception as e:
        print(f"Error processing {src_path}: {e}")

if __name__ == "__main__":
    # Ensure assets directory exists
    os.makedirs("assets", exist_ok=True)
    
    # Process Levent Polat image
    levent_files = glob.glob("levent polat*")
    if levent_files:
        process_image(levent_files[0], "assets/levent_polat.png")
    else:
        print("Source file for Levent Polat not found.")
        
    # Process Emre Durmus image
    emre_files = glob.glob("emre durmus*")
    if emre_files:
        process_image(emre_files[0], "assets/emre_durmus.png")
    else:
        print("Source file for Emre Durmus not found.")
