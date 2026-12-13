""" pygame view factory
@author: LucaGoubelle """
from pyrubikIHM.views.pg_view import PGView
from pyrubikIHM.views.pg_2x2_view import Pygame2x2View
from pyrubikIHM.views.pg_3x3_view import Pygame3x3View
from pyrubikIHM.views.pg_4x4_view import Pygame4x4View
from pyrubikIHM.views.pg_5x5_view import Pygame5x5View
from pyrubikIHM.views.pg_6x6_view import Pygame6x6View
from pyrubikIHM.views.pg_7x7_view import Pygame7x7View

class PGViewFactory:
    """ pygame view factory """

    def make(self, size: int) -> PGView:
        match size:
            case 2: return Pygame2x2View("2x2")
            case 3: return Pygame3x3View("3x3")
            case 4: return Pygame4x4View("4x4")
            case 5: return Pygame5x5View("5x5")
            case 6: return Pygame6x6View("6x6")
            case 7: return Pygame7x7View("7x7")
            case _: return Pygame3x3View("3x3")
