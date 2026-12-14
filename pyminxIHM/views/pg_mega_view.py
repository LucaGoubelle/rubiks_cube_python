""" pygame megaminx view 
@author: LucaGoubelle """
import pygame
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
                case pygame.K_k: self.minx = self.mover.simple_move(self.minx, "U")
                case pygame.K_m: self.minx = self.mover.simple_move(self.minx, "U'")
                case pygame.K_d: self.minx = self.mover.simple_move(self.minx, "DL")
                case pygame.K_q: self.minx = self.mover.simple_move(self.minx, "DL'")
                case pygame.K_c: self.minx = self.mover.simple_move(self.minx, "DR")
                case pygame.K_w: self.minx = self.mover.simple_move(self.minx, "DR'")
                case pygame.K_o: self.minx = self.mover.simple_move(self.minx, "R")
                case pygame.K_l: self.minx = self.mover.simple_move(self.minx, "R'")
                case pygame.K_s: self.minx = self.mover.simple_move(self.minx, "L")
                case pygame.K_z: self.minx = self.mover.simple_move(self.minx, "L'")
                case pygame.K_j: self.minx = self.mover.simple_move(self.minx, "F")
                case pygame.K_f: self.minx = self.mover.simple_move(self.minx, "F'")
                case pygame.K_LEFT: self.minx = self.mover.simple_move(self.minx, "y")
                case pygame.K_RIGHT: self.minx = self.mover.simple_move(self.minx, "y'")
