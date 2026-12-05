""" pygame master kilominx view """
from pyminx.data.minx_factory import MinxFactory
from pyminxIHM.pg_drawers.pg_draw_mk import PGMasterKilominxDrawer
from pyminxIHM.views.pg_view import PGView

class PygameMasterKilominxView(PGView):
    """ pygame master kilominx view """
    
    def __init__(self, title):
        super().__init__(title)
        self.drawer = PGMasterKilominxDrawer()
        factory = MinxFactory()
        self.minx = factory.make("master_kilominx")
        
    def _render(self):
        self.drawer.draw(self.screen, self.minx)

    def _handle_events(self, event):
        pass
