from PIL import Image
import os
from datetime import date


class ImageHandler:
    def __init__(self, filename):
        self.filename = filename

    def add_date(self):

        img = Image.open(self.filename)
        dates = date.today()
        new_filename = f"{self.filename}_{dates}.png"
        img.save(new_filename)
        return new_filename 

    def crop_image(self):

        img = Image.open(self.filename)
        print("Обрезка изображения...")
        changed_size = (img.width // 2, img.height // 2)
        img = img.resize(size)
        print("Результат: ")
        img.show()
        print(f"размеры измененного изображения: {img.size} ")
        return img

class ImageProcessor:

    def text(img):

        print("Зашрузка надписи...")
        draw = ImageDraw.Draw(img)
        draw.text((10, 10), "Вариант 5", fill=(0, 0, 0, 255), font=font)
        print("Результат: ")
        img.show()
        return

    def filters(img):

        print("Применение фильтра...")
        img = img.filter(ImageFilter.EMBOSS)
        print("Результат: ")
        img.show()
        return 


    
    
image = ImageHandler("image.jpg")
image.add_date()
image.crop_image()
