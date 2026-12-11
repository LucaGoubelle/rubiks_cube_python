""" megaminx std moves 
@author: LucaGoubelle """
from pyminx.data.models.megaminx import Megaminx
from pyminx.moves.megaminx.megaminx_moves import MegaminxMoves

class MegaminxSTDMoves(MegaminxMoves):
    """
    megaminx standard moves
    provide moves for:
    - U => up face
    - D => down face
    - L => left face
    - R => right face
    - F => front face
    """

    def move_U(self, minx: Megaminx) -> Megaminx:
        minx.up = self.rh.rotate(minx.up)
        
        newFront = [[minx.right[0][0], minx.right[0][1], minx.right[0][2],
            "", "", "", "", "", "", ""], [""]
        ]
        newLeft = [[minx.front[0][0], minx.front[0][1], minx.front[0][2],
            "", "", "", "", "", "", ""], [""]
        ]
        newRight = [[minx.back_right[0][0], minx.back_right[0][1], minx.back_right[0][2],
            "", "", "", "", "", "", ""], [""]
        ]
        newBackLeft = [[minx.left[0][0], minx.left[0][1], minx.left[0][2],
            "", "", "", "", "", "", ""], [""]
        ]
        newBackRight = [[minx.back_left[0][0], minx.back_left[0][1], minx.back_left[0][2],
            "", "", "", "", "", "", ""], [""]
        ]
        
        minx.front = self.rh.transfert(minx.front, newFront)
        minx.left = self.rh.transfert(minx.left, newLeft)
        minx.right = self.rh.transfert(minx.right, newRight)
        minx.backLeft = self.rh.transfert(minx.back_left, newBackLeft)
        minx.backRight = self.rh.transfert(minx.back_right, newBackRight)
        
        return minx
    
    def move_U_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_U(minx)
        return minx
    
    def move_U2(self, minx: Megaminx) -> Megaminx:
        for _ in range(2):
            minx = self.move_U(minx)
        return minx
    
    def move_D(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx
    
    
    def move_L(self, minx: Megaminx) -> Megaminx:
        minx.left = self.rh.rotate(minx.left)
        
        newUp = self.rh.copy_face(minx.up)
        newFront = self.rh.copy_face(minx.front)
        newDL = self.rh.copy_face(minx.down_left)
        newAL = self.rh.copy_face(minx.abs_left)
        newBL = self.rh.copy_face(minx.back_left)
        
        minx.front[0][0] = newUp[0][8]
        minx.front[0][8] = newUp[0][6]
        minx.front[0][9] = newUp[0][7]
        
        minx.up[0][6] = newBL[0][2]
        minx.up[0][7] = newBL[0][3]
        minx.up[0][8] = newBL[0][4]
        
        minx.back_left[0][2] = newAL[0][0]
        minx.back_left[0][3] = newAL[0][1]
        minx.back_left[0][4] = newAL[0][2]
        
        minx.abs_left[0][0] = newDL[0][8]
        minx.abs_left[0][1] = newDL[0][9]
        minx.abs_left[0][2] = newDL[0][0]
        
        minx.down_left[0][0] = newFront[0][0]
        minx.down_left[0][8] = newFront[0][8]
        minx.down_left[0][9] = newFront[0][9]
        
        return minx
    
    def move_L_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_L(minx)
        return minx

    def move_L2(self, minx: Megaminx) -> Megaminx:
        for _ in range(2):
            minx = self.move_L(minx)
        return minx
    
    def move_R(self, minx: Megaminx) -> Megaminx:
        minx.right = self.rh.rotate(minx.right)
        
        newFront = self.rh.copy_face(minx.front)
        newUp = self.rh.copy_face(minx.up)
        newDR = self.rh.copy_face(minx.down_right)
        newAR = self.rh.copy_face(minx.abs_right)
        newBR = self.rh.copy_face(minx.back_right)
        
        minx.up[0][2] = newFront[0][2]
        minx.up[0][3] = newFront[0][3]
        minx.up[0][4] = newFront[0][4]
        
        minx.front[0][2] = newDR[0][0]
        minx.front[0][3] = newDR[0][1]
        minx.front[0][4] = newDR[0][2]
        
        minx.down_right[0][0] = newAR[0][8]
        minx.down_right[0][1] = newAR[0][9]
        minx.down_right[0][2] = newAR[0][0]
        
        minx.abs_right[0][0] = newBR[0][0]
        minx.abs_right[0][8] = newBR[0][8]
        minx.abs_right[0][9] = newBR[0][9]
        
        minx.back_right[0][0] = newUp[0][4]
        minx.back_right[0][8] = newUp[0][2]
        minx.back_right[0][9] = newUp[0][3]
        
        return minx
    
    def move_R_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_R(minx)
        return minx

    def move_R2(self, minx: Megaminx) -> Megaminx:
        for _ in range(2):
            minx = self.move_R(minx)
        return minx
    
    def move_F(self, minx: Megaminx) -> Megaminx:
        minx.front = self.rh.rotate(minx.front)
        
        newUp = self.rh.copy_face(minx.up)
        newLeft = self.rh.copy_face(minx.left)
        newRight = self.rh.copy_face(minx.right)
        newDL = self.rh.copy_face(minx.down_left)
        newDR = self.rh.copy_face(minx.down_right)
        
        minx.up[0][4] = newLeft[0][2]
        minx.up[0][5] = newLeft[0][3]
        minx.up[0][6] = newLeft[0][4]
        
        minx.right[0][0] = newUp[0][6]
        minx.right[0][8] = newUp[0][4]
        minx.right[0][9] = newUp[0][5]
        
        minx.left[0][2] = newDL[0][0]
        minx.left[0][3] = newDL[0][1]
        minx.left[0][4] = newDL[0][2]
        
        minx.down_left[0][0] = newDR[0][8]
        minx.down_left[0][1] = newDR[0][9]
        minx.down_left[0][2] = newDR[0][0]
        
        minx.down_right[0][0] = newRight[0][0]
        minx.down_right[0][8] = newRight[0][8]
        minx.down_right[0][9] = newRight[0][9]

        return minx

    def move_F_prime(self, minx: Megaminx) -> Megaminx:
        for _ in range(4):
            minx = self.move_F(minx)
        return minx

    def move_F2(self, minx: Megaminx) -> Megaminx:
        for _ in range(2):
            minx = self.move_F2(minx)
        return minx
