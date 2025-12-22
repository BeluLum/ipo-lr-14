from PIL import ImageDraw,ImageFilter

class ImageProcessor:
    def __init__(self, img):
        self.image = img

    def text(self):
        self.image = self.image.convert('RGBA')
        print("Зашрузка надписи...")
        draw = ImageDraw.Draw(self.image)
        x, y = self.image.size 
        draw.text((x - 100, y - 100), "Variant 5", fill=(0, 0, 0, 255))
        print("Результат: ")
        self.image.show()
        return

    def filter(self):

        print("Применение фильтра...")
        self.image = self.image.filter(ImageFilter.EMBOSS)
        print("Результат: ")
        self.image.show()
        return 