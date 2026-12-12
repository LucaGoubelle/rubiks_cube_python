""" mk ulrf moves 
@author: LucaGoubelle """
from pyminx.data.models.master_kilominx import MasterKilominx
from pyminx.moves.master_kilominx.mk_moves import MasterKilominxMoves


class MasterKilominxULRFMoves(MasterKilominxMoves):
    """ mk ulrf moves """
    
    def __init__(self):
        super().__init__()

    def move_U(self, minx: MasterKilominx) -> MasterKilominx:
        """ move U """
        minx.up = self.rh.rotate(minx.up)
        
        new_front = self.rh.gen_empty_face()
        new_left = self.rh.gen_empty_face()
        new_right = self.rh.gen_empty_face()
        new_back_left = self.rh.gen_empty_face()
        new_back_right = self.rh.gen_empty_face()
        
        for i in range(4):
            new_front[0][i] = minx.right[0][i]
            new_left[0][i] = minx.front[0][i]
            new_right[0][i] = minx.back_right[0][i]
            new_back_left[0][i] = minx.left[0][i]
            new_back_right[0][i] = minx.back_left[0][i]
        
        minx.front = self.rh.transfert(minx.front, new_front)
        minx.left = self.rh.transfert(minx.left, new_left)
        minx.right = self.rh.transfert(minx.right, new_right)
        minx.back_left = self.rh.transfert(minx.back_left, new_back_left)
        minx.back_right = self.rh.transfert(minx.back_right, new_back_right)
        
        return minx

    def move_U_prime(self, minx: MasterKilominx) -> MasterKilominx:
        """ move U prime """
        for _ in range(4):
            minx = self.move_U(minx)
        return minx
