""" megaminx axis moves 
@author: LucaGoubelle """
from pyminx.data.models.megaminx import Megaminx
from pyminx.moves.megaminx.megaminx_moves import MegaminxMoves


class MegaminxAxisMoves(MegaminxMoves):
    """ megaminx axis moves """
    
    
    def move_y(self, minx: Megaminx) -> Megaminx:
        """ move y """
        minx.up = self.rh.rotate(minx.up)
        minx.down = self.rh.rotate_async(minx.down)

        new_front = self.rh.copy_face(minx.right)
        new_right = self.rh.copy_face(minx.back_right)
        new_left = self.rh.copy_face(minx.front)
        new_back_left = self.rh.copy_face(minx.left)
        new_back_right = self.rh.copy_face(minx.back_left)

        new_down_left = self.rh.copy_face(minx.down_right)
        new_down_right = self.rh.copy_face(minx.abs_right)
        new_abs_left = self.rh.copy_face(minx.down_left)
        new_abs_right = self.rh.copy_face(minx.back)
        new_back = self.rh.copy_face(minx.abs_left)

        minx.front = self.rh.transfert(minx.front, new_front)
        minx.right = self.rh.transfert(minx.right, new_right)
        minx.left = self.rh.transfert(minx.left, new_left)
        minx.back_left = self.rh.transfert(minx.back_left, new_back_left)
        minx.back_right = self.rh.transfert(minx.back_right, new_back_right)

        minx.down_left = self.rh.transfert(minx.down_left, new_down_left)
        minx.down_right = self.rh.transfert(minx.down_right, new_down_right)
        minx.abs_left = self.rh.transfert(minx.abs_left, new_abs_left)
        minx.abs_right = self.rh.transfert(minx.abs_right, new_abs_right)
        minx.back = self.rh.transfert(minx.back, new_back)
        
        return minx
    
    
    def move_y_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_y(minx)
        return minx
    
    
    def move_xl(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx
    
    
    def move_xl_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_xl(minx)
        return minx
    
    
    def move_xr(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx
    
    
    def move_xr_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_xr(minx)
        return minx
    
    
    def move_z(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx
    
    
    def move_z_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_z(minx)
        return minx
