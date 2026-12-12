""" mk axis moves 
@author: LucaGoubelle """
from pyminx.moves.master_kilominx.mk_moves import MasterKilominxMoves
from pyminx.data.models.master_kilominx import MasterKilominx

class MasterKilominxAxisMoves(MasterKilominxMoves):
    """ mk axis moves """
    
    def __init__(self):
        super().__init__()
        
    def move_y(self, minx: MasterKilominx) -> MasterKilominx:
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
    
    def move_y_prime(self, minx: MasterKilominx) -> MasterKilominx:
        """ move y prime """
        for _ in range(4):
            minx = self.move_y(minx)
        return minx
