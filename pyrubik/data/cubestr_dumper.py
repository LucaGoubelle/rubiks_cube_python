""" cubestr dumper 
@author: LucaGoubelle """
from pyrubik.data.cube import Cube

class CubestrDumper:
    """ dump cube to string letters color format """
    
    def __init__(self):
        self.hmap = {
            "green": "G",
            "blue": "B",
            "red": "R",
            "orange": "O",
            "yellow": "Y",
            "white": "W"
        }
        
    def _encode_face(self, face):
        """ encode face with char dict in self """
        content: list[str] = []
        for row in face:
            for elem in row:
                content.append(self.hmap[elem] if elem in self.hmap else "?")
        return "".join(content)
        
    def dump(self, cube: Cube) -> str:
        """ dump cube to string letters color format
        example:
        
        WBOOGBOWG_ //back face
        GRGRYRYGG_ //up face
        BOWWBGBRR_ //front face
        YYOYOBRBW_ //left face
        OWRYRYBGW_ //right face
        YWBGWOROY //down face
        """
        content: list[str] = []
        content.append(self._encode_face(cube.back) + "_")
        content.append(self._encode_face(cube.up) + "_")
        content.append(self._encode_face(cube.front) + "_")
        content.append(self._encode_face(cube.left) + "_")
        content.append(self._encode_face(cube.right) + "_")
        content.append(self._encode_face(cube.down))
        return "".join(content)
