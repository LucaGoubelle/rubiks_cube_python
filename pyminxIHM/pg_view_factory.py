""" pygame minx view factory
@author: LucaGoubelle """
from pyminxIHM.views.pg_kilo_view import PygameKilominxView
from pyminxIHM.views.pg_mega_view import PygameMegaminxView
from pyminxIHM.views.pg_mk_view import PygameMasterKilominxView
from pyminxIHM.views.pg_view import PGView


class PGMinxViewFactory:
    """ view factory """
    
    def make(self, type_puzzle: str) -> PGView:
        match type_puzzle:
            case "kilominx": return PygameKilominxView(type_puzzle)
            case "megaminx": return PygameMegaminxView(type_puzzle)
            case "master_kilominx": return PygameMasterKilominxView(type_puzzle)
            case _: return PygameMegaminxView("megaminx")
