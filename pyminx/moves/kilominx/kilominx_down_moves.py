""" kilominx down moves
@author: LucaGoubelle """
from pyminx.data.models.kilominx import Kilominx
from pyminx.moves.kilominx.kilominx_moves import KilominxMoves


class KilominxDownMoves(KilominxMoves):
    """ Kilominx down moves """
    
    def __init__(self):
        super().__init__()
        
    def move_D(self, minx: Kilominx) -> Kilominx:
        """ move Down face """
        minx.down = self.rh.rotate(minx.down)
        
        new_DL = self.rh.copy_face(minx.down_left)
        new_DR = self.rh.copy_face(minx.down_right)
        new_AL = self.rh.copy_face(minx.abs_left)
        new_AR = self.rh.copy_face(minx.abs_right)
        new_back = self.rh.copy_face(minx.back)
        
        for i in range(2,4):
            minx.down_left[i] = new_AL[i]
            minx.down_right[i] = new_DL[i]
            minx.abs_left[i] = new_back[i]
            minx.abs_right[i] = new_DR[i]
            minx.back[i] = new_AR[i]
        
        return minx

    def move_D_prime(self, minx: Kilominx) -> Kilominx:
        """ move Down face prime """
        for _ in range(4):
            minx = self.move_D(minx)
        return minx

    def move_D2(self, minx: Kilominx) -> Kilominx:
        """ move Down face twice """
        for _ in range(2):
            minx = self.move_D(minx)
        return minx

    def move_DL(self, minx: Kilominx) -> Kilominx:
        """ move Down Left face """
        minx.down_left = self.rh.rotate(minx.down_left)
        
        new_front = self.rh.copy_face(minx.front)
        new_DR = self.rh.copy_face(minx.down_right)
        new_left = self.rh.copy_face(minx.left)
        new_AL = self.rh.copy_face(minx.abs_left)
        new_down = self.rh.copy_face(minx.down)
        
        minx.front[3] = new_left[2]
        minx.front[4] = new_left[3]
        
        minx.left[2] = new_AL[1]
        minx.left[3] = new_AL[2]
        
        minx.down_right[3] = new_front[3]
        minx.down_right[4] = new_front[4]
        
        minx.down[0] = new_DR[4]
        minx.down[4] = new_DR[3]
        
        minx.abs_left[1] = new_down[4]
        minx.abs_left[2] = new_down[0]
        
        return minx

    def move_DL_prime(self, minx: Kilominx) -> Kilominx:
        """ move Down Left prime """
        for _ in range(4):
            minx = self.move_DL(minx)
        return minx
    
    def move_DL2(self, minx: Kilominx) -> Kilominx:
        """ move Down Left twice """
        for _ in range(2):
            minx = self.move_DL(minx)
        return minx
