import pygame
from pyminx.data.minx_factory import MinxFactory
from pyminx.moves.mover_factory import MinxMoverFactory
from pyminxIHM.pg_drawers.pg_draw_megaminx import PGMegaminxDrawer
from pyminxIHM.views.pg_view import PGView


class PygameMegaminxView(PGView):
    """ pygame megaminx view """

    def __init__(self, title):
        super().__init__(title)
        self.pg_draw_mega = PGMegaminxDrawer()
        
    def _render(self):
        self.pg_draw_mega.draw(self.screen, self.minx)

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
