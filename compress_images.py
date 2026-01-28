import os
from PIL import Image

def compress_image(input_path, output_path, target_size_kb=300, quality=95):
    """
    Compresses an image to be under the target size while maintaining quality.
    """
    img = Image.open(input_path)
    
    # If image is RGBA, convert to RGB for JPEG
    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")
        
    while quality > 10:
        img.save(output_path, "JPEG", quality=quality, optimize=True)
        if os.path.getsize(output_path) <= target_size_kb * 1024:
            break
        quality -= 5
    
    print(f"Compressed {os.path.basename(input_path)}: {os.path.getsize(output_path) / 1024:.2f} KB (Quality: {quality})")

def main():
    image_dir = r"f:\Luohino\Portfolio projects\L-Chat\assets\images"
    onboarding_images = ["onboarding_1.jpg", "onboarding_2.jpg", "onboarding_3.jpg"]
    
    for img_name in onboarding_images:
        input_path = os.path.join(image_dir, img_name)
        if os.path.exists(input_path):
            # Compress in place
            compress_image(input_path, input_path, target_size_kb=290)
        else:
            print(f"File not found: {input_path}")

if __name__ == "__main__":
    main()
