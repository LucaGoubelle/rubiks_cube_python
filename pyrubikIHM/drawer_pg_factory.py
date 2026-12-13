""" drawer factory
@author: LucaGoubelle """
from pyrubikIHM.pg_drawers.cube_pg_drawer import CubePGDrawer
from pyrubikIHM.pg_drawers.pg_draw_2x2 import PGDrawer2x2
from pyrubikIHM.pg_drawers.pg_draw_3x3 import PGDrawer3x3
from pyrubikIHM.pg_drawers.pg_draw_4x4 import PGDrawer4x4
from pyrubikIHM.pg_drawers.pg_draw_5x5 import PGDrawer5x5
from pyrubikIHM.pg_drawers.pg_draw_6x6 import PGDrawer6x6
from pyrubikIHM.pg_drawers.pg_draw_7x7 import PGDrawer7x7

class DrawerPGFactory:
    """ drawer factory """
    
    def make(self, size: int) -> CubePGDrawer:
        match size:
            case 2: return PGDrawer2x2()
            case 3: return PGDrawer3x3()
            case 4: return PGDrawer4x4()
            case 5: return PGDrawer5x5()
            case 6: return PGDrawer6x6()
            case 7: return PGDrawer7x7()
            case _: return PGDrawer3x3()
