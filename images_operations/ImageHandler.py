from PIL import Image
from datetime import date
from ImageProcessor import ImageProcessor

class ImageHandler:
    def __init__(self, filename):
        self.filename = filename
        self.img = Image.open(filename)
        self.processor = ImageProcessor(self.img)

    def add_date(self):

        img = Image.open(self.filename)
        dates = date.today()
        new_filename = f"{self.filename}_{dates}.png"
        img.save(new_filename)
        return new_filename 

    def crop_image(self):

        img = Image.open(self.filename)
        print("Обрезка изображения...")
        size = (img.width // 2, img.height // 2)
        img = img.resize(size)
        print("Результат: ")
        img.show()
        print(f"размеры измененного изображения: {img.size} ")
        return img