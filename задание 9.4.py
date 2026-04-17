from PIL import Image, ImageDraw, ImageFont

images = ["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg"]

for file in images:
    with Image.open(file) as image:
        draw = ImageDraw.Draw(image)
        watermark_text = "Watermark"
        font = ImageFont.truetype("arial.ttf", 36)
        x = image.width - 200
        y = image.height - 200
        draw.text((x, y), watermark_text, fill=(255, 255, 255), font=font)

        image.save(f"wm_{file}")
