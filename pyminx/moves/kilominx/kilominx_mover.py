""" kilominx mover 
@author: LucaGoubelle """
from pyminx.data.models.kilominx import Kilominx
from pyminx.moves.minx_mover import MinxMover
from pyminx.moves.kilominx.kilominx_axis_moves import KilominxAxisMoves
from pyminx.moves.kilominx.kilominx_ulfr_moves import KilominxULRFMoves
from pyminx.moves.kilominx.kilominx_down_moves import KilominxDownMoves


class KilominxMover(MinxMover):
    """ kilominx mover object, provide moving puzzle methods """

    def __init__(self):
        self.ulrf_moves = KilominxULRFMoves()
        self.axis_moves = KilominxAxisMoves()
        self.down_moves = KilominxDownMoves()

    def simple_move(self, minx: Kilominx, mv: str) -> Kilominx:
        match mv:
            case "U": return self.ulrf_moves.move_U(minx)
            case "U'": return self.ulrf_moves.move_U_prime(minx)
            case "D": return self.down_moves.move_D(minx)
            case "D'": return self.down_moves.move_D_prime(minx)
            case "DL": return self.down_moves.move_DL(minx)
            case "DL'": return self.down_moves.move_DL_prime(minx)
            case "L": return self.ulrf_moves.move_L(minx)
            case "L'": return self.ulrf_moves.move_L_prime(minx)
            case "R": return self.ulrf_moves.move_R(minx)
            case "R'": return self.ulrf_moves.move_R_prime(minx)
            case "F": return self.ulrf_moves.move_F(minx)
            case "F'": return self.ulrf_moves.move_F_prime(minx)
            case "y": return self.axis_moves.move_y(minx)
            case "y'": return self.axis_moves.move_y_prime(minx)
            case _: return minx
