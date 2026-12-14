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
        minx.down_left = self.rh.rotate(minx.down_left)
        
        new_front = self.rh.copy_face(minx.front)
        new_left = self.rh.copy_face(minx.left)
        new_down = self.rh.copy_face(minx.down)
        new_AL = self.rh.copy_face(minx.abs_left)
        new_DR = self.rh.copy_face(minx.down_right)
        
        minx.front[0][6] = new_left[0][4]
        minx.front[0][7] = new_left[0][5]
        minx.front[0][8] = new_left[0][6]
        
        minx.left[0][4] = new_AL[0][2]
        minx.left[0][5] = new_AL[0][3]
        minx.left[0][6] = new_AL[0][4]
        
        minx.abs_left[0][2] = new_down[0][8]
        minx.abs_left[0][3] = new_down[0][9]
        minx.abs_left[0][4] = new_down[0][0]
        
        minx.down[0][0] = new_DR[0][8]
        minx.down[0][8] = new_DR[0][6]
        minx.down[0][9] = new_DR[0][7]
        
        minx.down_right[0][6] = new_front[0][6]
        minx.down_right[0][7] = new_front[0][7]
        minx.down_right[0][8] = new_front[0][8]
        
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
        minx.down_right = self.rh.rotate(minx.down_right)
        
        new_front = self.rh.copy_face(minx.front)
        new_down = self.rh.copy_face(minx.down)
        new_DL = self.rh.copy_face(minx.down_left)
        new_AR = self.rh.copy_face(minx.abs_right)
        new_right = self.rh.copy_face(minx.right)
        
        minx.front[0][4] = new_DL[0][2]
        minx.front[0][5] = new_DL[0][3]
        minx.front[0][6] = new_DL[0][4]
        
        minx.down_left[0][2] = new_down[0][0]
        minx.down_left[0][3] = new_down[0][1]
        minx.down_left[0][4] = new_down[0][2]
        
        minx.down[0][0] = new_AR[0][6]
        minx.down[0][1] = new_AR[0][7]
        minx.down[0][2] = new_AR[0][8]
        
        minx.abs_right[0][6] = new_right[0][6]
        minx.abs_right[0][7] = new_right[0][7]
        minx.abs_right[0][8] = new_right[0][8]
        
        minx.right[0][6] = new_front[0][4]
        minx.right[0][7] = new_front[0][5]
        minx.right[0][8] = new_front[0][6]
        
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
