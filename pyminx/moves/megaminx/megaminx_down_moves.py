""" megaminx down moves 
@author: LucaGoubelle """
from pyminx.data.models.megaminx import Megaminx
from pyminx.moves.megaminx.megaminx_moves import MegaminxMoves

class MegaminxDownMoves(MegaminxMoves):
    """ megaminx down moves """
    
    def move_D(self, minx: Megaminx) -> Megaminx:
        """ move down face """
        minx.down = self.rh.rotate(minx.down)
        
        newDL = self.rh.copy_face(minx.down_left)
        newDR = self.rh.copy_face(minx.down_right)
        newAL = self.rh.copy_face(minx.abs_left)
        newAR = self.rh.copy_face(minx.abs_right)
        newBack = self.rh.copy_face(minx.back)
        
        for i in range(4,7,1):
            minx.down_right[0][i] = newDL[0][i]
            minx.down_left[0][i] = newAL[0][i]
            minx.abs_left[0][i] = newBack[0][i]
            minx.back[0][i] = newAR[0][i]
            minx.abs_right[0][i] = newDR[0][i]
        
        return minx

    def move_D_prime(self, minx: Megaminx) -> Megaminx:
        """ move down face prime """
        for _ in range(4):
            minx = self.move_D(minx)
        return minx

    def move_D2(self, minx: Megaminx) -> Megaminx:
        """ move down face twice """
        for _ in range(2):
            minx = self.move_D(minx)
        return minx

    def move_DL(self, minx: Megaminx) -> Megaminx:
        """ move Down Left face """
        # todo: implement this
        return minx
    
    def move_DL_prime(self, minx: Megaminx) -> Megaminx:
        """ move Down Left face prime """
        for _ in range(4):
            minx = self.move_DL(minx)
        return minx

    def move_DL2(self, minx: Megaminx) -> Megaminx:
        """ move Down Left face twice """
        for _ in range(2):
            minx = self.move_DL(minx)
        return minx
    
    def move_DR(self, minx: Megaminx) -> Megaminx:
        """ move Down Left face """
        # todo: implement this
        return minx
        
    def move_DR_prime(self, minx: Megaminx) -> Megaminx:
        """ move Down Left face prime """
        for _ in range(4):
            minx = self.move_DR(minx)
        return minx

    def move_DR2(self, minx: Megaminx) -> Megaminx:
        """ move Down Left face twice """
        for _ in range(2):
            minx = self.move_DR(minx)
        return minx
