""" scrambling moves """
from pyminx.data.models.megaminx import Megaminx
from pyminx.moves.megaminx.megaminx_moves import MegaminxMoves


class MegaminxScrambleMoves(MegaminxMoves):
    """
    megaminx scramble moves
    provide scrambling moves like:
    - DPP => D++
    - DMM => D--
    - etc...
    @author: LucaGoubelle
    """

    def move_DPP(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx

    def move_DMM(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx

    def move_DP(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx

    def move_DM(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx

    def move_RPP(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx

    def move_RMM(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx

    def move_RP(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx

    def move_RM(self, minx: Megaminx) -> Megaminx:
        #TODO: implement this
        return minx
