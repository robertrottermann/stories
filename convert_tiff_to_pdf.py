import os
from PIL import Image, ImageFile

# Allow Pillow to open truncated/corrupt images
ImageFile.LOAD_TRUNCATED_IMAGES = True

input_folder = './'
output_folder = './pdf_outputs/'
os.makedirs(output_folder, exist_ok=True)

def convert_tiff_to_pdf(input_path, output_path):
    try:
        with Image.open(input_path) as image:
            images = []
            try:
                while True:
                    images.append(image.copy().convert('RGB'))
                    image.seek(image.tell() + 1)
            except EOFError:
                pass
            if images:
                images[0].save(output_path, save_all=True, append_images=images[1:], format='PDF')
            else:
                image.convert('RGB').save(output_path, 'PDF')
        print(f"Converted: {input_path} -> {output_path}")
    except Exception as e:
        print(f"Error converting {input_path}: {e}")

for filename in os.listdir(input_folder):
    if filename.lower().endswith('.tiff') or filename.lower().endswith('.tif'):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + '.pdf')
        convert_tiff_to_pdf(input_path, output_path)


# Iterate over all TIFF files in the input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith('.tiff') or filename.lower().endswith('.tif'):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + '.pdf')
        convert_tiff_to_pdf(input_path, output_path)
