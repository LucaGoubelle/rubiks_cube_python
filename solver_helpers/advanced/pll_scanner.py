""" PLL Scanner 
@author: LucaGoubelle """
from pyrubik.data.cube import Cube, Face

class PLLScanner:
    """ PLL (Permutation Last Layer) Scanner """
    
    def __init__(self):
        self.hmap = {
            "blue": "B",
            "red": "R",
            "orange": "O",
            "green": "G",
            "yellow": "Y",
            "white": "W",
        }
        
    def _scan_part(self, face: Face) -> str:
        elems: list[str] = []
        for elem in face[0]:
            elems.append(self.hmap[elem])
        return "".join(elems)
        
    def scan_PLL(self, cube: Cube) -> str:
        """ scan the PLL config on the top face,
        return a string with chars colors
        ( B => blue, R => red, G => green, etc...)
        """
        result: list[str] = []
        result.append(self._scan_part(cube.front))
        result.append("_")
        result.append(self._scan_part(cube.right))
        result.append("_")
        result.append(self._scan_part(cube.back))
        result.append("_")
        result.append(self._scan_part(cube.left))
        return "".join(result)
