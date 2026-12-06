""" pygame master kilominx view """
import pygame

from pyminxIHM.pg_drawers.pg_draw_mk import PGMasterKilominxDrawer
from pyminxIHM.views.pg_view import PGView

class PygameMasterKilominxView(PGView):
    """ pygame master kilominx view """
    
    def __init__(self, title):
        super().__init__(title)
        self.drawer = PGMasterKilominxDrawer()
        
    def _render(self):
        self.drawer.draw(self.screen, self.minx)

    def _handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            match event.key:
                case pygame.K_k:
                    self.minx = self.mover.simple_move(self.minx, "U")
                case pygame.K_m:
                    self.minx = self.mover.simple_move(self.minx, "U'")
                case pygame.K_LEFT:
                    self.minx = self.mover.simple_move(self.minx, "y")
                case pygame.K_RIGHT:
                    self.minx = self.mover.simple_move(self.minx, "y'")
