""" megaminx mover 
@author: LucaGoubelle """
from pyminx.data.models.megaminx import Megaminx
from pyminx.moves.minx_mover import MinxMover
from pyminx.moves.megaminx.megaminx_down_moves import MegaminxDownMoves
from pyminx.moves.megaminx.megaminx_axis_moves import MegaminxAxisMoves
from pyminx.moves.megaminx.megaminx_std_moves import MegaminxSTDMoves
from pyminx.moves.megaminx.megaminx_scramble_moves import MegaminxScrambleMoves


class MegaminxMover(MinxMover):
    """ megaminx mover """
    
    def __init__(self):
        self.std_moves = MegaminxSTDMoves()
        self.axis_moves = MegaminxAxisMoves()
        self.down_move = MegaminxDownMoves()
        self.scramble_moves = MegaminxScrambleMoves()

    def simple_move(self, minx: Megaminx, mv: str) -> Megaminx:
        match mv:
            case "U": return self.std_moves.move_U(minx)
            case "U'": return self.std_moves.move_U_prime(minx)
            case "U2": return self.std_moves.move_U2(minx)
            
            case "D": return self.down_move.move_D(minx)
            case "D'": return self.down_move.move_D_prime(minx)
            case "D2": return self.down_move.move_D2(minx)
            
            case "DL": return self.down_move.move_DL(minx)
            case "DL'": return self.down_move.move_DL_prime(minx)
            case "DL2": return self.down_move.move_DL2(minx)
            
            case "DR": return self.down_move.move_DR(minx)
            case "DR'": return self.down_move.move_DR_prime(minx)
            case "DR2": return self.down_move.move_DR2(minx)
            
            case "L": return self.std_moves.move_L(minx)
            case "L'": return self.std_moves.move_L_prime(minx)
            case "L2": return self.std_moves.move_L2(minx)
            
            case "R": return self.std_moves.move_R(minx)
            case "R'": return self.std_moves.move_R_prime(minx)
            case "R2": return self.std_moves.move_R2(minx)
            
            case "F": return self.std_moves.move_F(minx)
            case "F'": return self.std_moves.move_F_prime(minx)
            case "F2": return self.std_moves.move_F2(minx)
            
            case "xl": return self.axis_moves.move_xl(minx)
            case "xr": return self.axis_moves.move_xr(minx)
            
            case "y": return self.axis_moves.move_y(minx)
            case "y'": return self.axis_moves.move_y_prime(minx)
            
            case "z": return self.axis_moves.move_z(minx)
            case "z'": return self.axis_moves.move_z_prime(minx)
            
            case "D++": return self.scramble_moves.move_DPP(minx)
            case "D+": return self.scramble_moves.move_DP(minx)
            case "D--": return self.scramble_moves.move_DMM(minx)
            case "D-": return self.scramble_moves.move_DM(minx)
            
            case "R++": return self.scramble_moves.move_RPP(minx)
            case "R+": return self.scramble_moves.move_RP(minx)
            case "R--": return self.scramble_moves.move_RMM(minx)
            case "R-": return self.scramble_moves.move_RM(minx)
            
            case _: return minx
