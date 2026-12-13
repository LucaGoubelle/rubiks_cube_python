""" center 5 seeker 
@author: LucaGoubelle """
from pyrubik.data.cube import Cube


class Center5Seeker:
    """ center 5 seeker """
    
    def _hmap_find_key(self, hmap: dict, color: str) -> str:
        """ find key in hmap """
        for k,v in hmap.items():
            if v == color:
                return k
        return "???"
    
    def seek_center_edge(self, cube: Cube, face: str, color: str):
        """ seek center edge on 5x5 """
        hmap_front = {}
        hmap_front["front::up"] = cube.front[1][2]
        hmap_front["front::down"] = cube.front[3][2]
        hmap_front["front::right"] = cube.front[2][3]
        hmap_front["front::left"] = cube.front[2][1]

        hmap_up = {}
        hmap_up["up::front"] = cube.up[3][2]
        hmap_up["up::left"] = cube.up[2][1]
        hmap_up["up::right"] = cube.up[2][3]
        hmap_up["up::back"] = cube.up[1][2]

        hmap_back = {}
        hmap_back["back::up"] = cube.back[1][2]
        hmap_back["back::down"] = cube.back[3][2]
        hmap_back["back::right"] = cube.back[2][1]
        hmap_back["back::left"] = cube.back[2][3]

        hmap_down = {}
        hmap_down["down::front"] = cube.down[1][2]
        hmap_down["down::back"] = cube.down[3][2]
        hmap_down["down::left"] = cube.down[2][1]
        hmap_down["down::right"] = cube.down[2][3]
        
        val: str = ""
        match face:
            case "front": val = self._hmap_find_key(hmap_front, color)
            case "up": val = self._hmap_find_key(hmap_up, color)
            case "back": val = self._hmap_find_key(hmap_back, color)
            case "down": val = self._hmap_find_key(hmap_down, color)
        return val
    
    def seek_center_corner(self, cube: Cube, face: str, color: str):
        """ seek center corner on 5x5 """
        hmap_front = {}
        hmap_front["front::up::right"] = cube.front[1][3]
        hmap_front["front::up::left"] = cube.front[1][1]
        hmap_front["front::down::right"] = cube.front[3][3]
        hmap_front["front::down::left"] = cube.front[3][1]

        hmap_up = {}
        hmap_up["up::front::left"] = cube.up[3][1]
        hmap_up["up::front::right"] = cube.up[3][3]
        hmap_up["up::back::left"] = cube.up[1][1]
        hmap_up["up::back::right"] = cube.up[1][3]

        hmap_back = {}
        hmap_back["back::up::right"] = cube.back[1][1]
        hmap_back["back::up::left"] = cube.back[1][3]
        hmap_back["back::down::right"] = cube.back[3][1]
        hmap_back["back::down::left"] = cube.back[3][3]

        hmap_down = {}
        hmap_down["down::front::left"] = cube.down[1][1]
        hmap_down["down::front::right"] = cube.down[1][3]
        hmap_down["down::back::left"] = cube.down[3][1]
        hmap_down["down::back::right"] = cube.down[3][3]

        val: str = ""
        match face:
            case "front": val = self._hmap_find_key(hmap_front, color)
            case "up": val = self._hmap_find_key(hmap_up, color)
            case "back": val = self._hmap_find_key(hmap_back, color)
            case "down": val = self._hmap_find_key(hmap_down, color)
        return val
