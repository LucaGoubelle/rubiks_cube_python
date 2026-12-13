""" Rubik cube Model 
@author: LucaGoubelle """
from typing import List

Face = List[List[str]]

class Cube:
    """ Rubik cube model """

    def __init__(self, b: Face, u: Face, f: Face, l: Face, r: Face, d: Face):
        self.back = b
        self.up = u
        self.front = f
        self.left = l
        self.right = r
        self.down = d

    def to_dict(self) -> dict:
        """ to dict """
        return {
            "back": self.back,
            "up": self.up,
            "front": self.front,
            "left": self.left,
            "right": self.right,
            "down": self.down,
        }
