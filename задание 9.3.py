from PIL import Image, ImageFilter
images = ["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg"]

for file in images:
    with Image.open(file) as image:
        sharpen_image = image.filter(ImageFilter.SHARPEN)
        name = f"sharpen_{file}"
        sharpen_image.save(name)
