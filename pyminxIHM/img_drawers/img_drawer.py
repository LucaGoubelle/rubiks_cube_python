""" img drawer mother class
@author: LucaGoubelle """
from PIL import Image, ImageDraw

class ImgDrawer:
    """ img drawer mother class """
    
    def draw(self, minx):
        """ draw a minx puzzle on PNG image """
        img = Image.new("RGB", (800, 600), "#323232")
        img1 = ImageDraw.Draw(img)
        self._draw_body(img1)
        self._draw_up(img1, minx.up)
        self._draw_front(img1, minx.front)
        self._draw_left(img1, minx.left)
        self._draw_right(img1, minx.right)
        self._draw_down_left(img1, minx.down_left)
        self._draw_down_right(img1, minx.down_right)
        img.show()
