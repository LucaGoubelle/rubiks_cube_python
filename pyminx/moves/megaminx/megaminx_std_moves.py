""" megaminx std moves """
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
    @author: LucaGoubelle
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
        #TODO: implement this
        return minx
    
    
    def move_R(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx
    
    
    def move_F(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx
