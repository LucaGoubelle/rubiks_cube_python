""" PGView
@author: LucaGoubelle """
import sys
import pygame

from pyrubik.data.cube_builder import CubeBuilder
from pyrubik.moves.mover import Mover
from pyrubik.moves.scrambler import CubeScrambler
from pyrubikIHM.drawer_pg_factory import DrawerPGFactory


class PGView:
    """ pygame view """
    
    def __init__(self, title: str):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((1200,780))
        pygame.display.set_caption(title)
        self.bgcolor = (32,32,32)
        self.builder = CubeBuilder()
        self.facto_drawer = DrawerPGFactory()
        self.mover = Mover()
        self.scrambler = CubeScrambler()
        
    def run(self):
        """ run pygame window """
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                self._handle_events(event)
            
            self.screen.fill(self.bgcolor)
            self._render()
            pygame.display.update()
            self.clock.tick(60)

    def _render(self):
        """ render graphics elements """
        pass

    def _handle_events(self, event):
        """ handle events """
        pass
