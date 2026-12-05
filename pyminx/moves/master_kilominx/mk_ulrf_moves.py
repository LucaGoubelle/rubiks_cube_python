""" mk ulrf moves """
from pyminx.moves.master_kilominx.mk_moves import MasterKilominxMoves


class MasterKilominxULRFMoves(MasterKilominxMoves):
    """
    mk ulrf moves
    """
    
    def __init__(self):
        super().__init__()

    def move_U(self, minx):
        # todo : implement this
        return minx

    def move_U_prime(self, minx):
        for _ in range(4):
            minx = self.move_U(minx)
        return minx
