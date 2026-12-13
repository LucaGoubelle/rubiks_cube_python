""" pygame 4x4 view 
@author: LucaGoubelle """
import pygame

from pyrubik.data.json_save_handler import JSONSaveHandler
from pyrubikIHM.views.pg_view import PGView


class Pygame4x4View(PGView):
    """ pygame 4x4 view """
    
    def __init__(self, title):
        super().__init__(title)
        self.cube = self.builder.build(4)
        self.drawer = self.facto_drawer.make(len(self.cube.front))
        self.json_save_handler = JSONSaveHandler()
        
    def _render(self):
        self.drawer.draw(self.screen, self.cube)

    def _handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            match event.key:
                case pygame.K_k:
                    self.cube = self.mover.simple_move(self.cube, "U")
                case pygame.K_m:
                    self.cube = self.mover.simple_move(self.cube, "U'")
                case pygame.K_o:
                    self.cube = self.mover.simple_move(self.cube, "R")
                case pygame.K_l:
                    self.cube = self.mover.simple_move(self.cube, "R'")
                case pygame.K_d:
                    self.cube = self.mover.simple_move(self.cube, "D")
                case pygame.K_q:
                    self.cube = self.mover.simple_move(self.cube, "D'")
                case pygame.K_s:
                    self.cube = self.mover.simple_move(self.cube, "L")
                case pygame.K_z:
                    self.cube = self.mover.simple_move(self.cube, "L'")
                case pygame.K_j:
                    self.cube = self.mover.simple_move(self.cube, "F")
                case pygame.K_f:
                    self.cube = self.mover.simple_move(self.cube, "F'")
                case pygame.K_g:
                    self.cube = self.mover.simple_move(self.cube, "B")
                case pygame.K_h:
                    self.cube = self.mover.simple_move(self.cube, "B'")
                case pygame.K_LEFT:
                    self.cube = self.mover.simple_move(self.cube, "y")
                case pygame.K_RIGHT:
                    self.cube = self.mover.simple_move(self.cube, "y'")
                case pygame.K_SPACE:
                    self.cube = self.scrambler.scramble(self.cube)
                case pygame.K_ESCAPE:
                    self.cube = self.builder.build(4)
                case pygame.K_1:
                    self.json_save_handler.save("4x4.json", self.cube)
                case pygame.K_0:
                    self.cube = self.json_save_handler.load("4x4.json")
