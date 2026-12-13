""" pygame view
@author: LucaGoubelle """
import sys
import pygame

from pyminx.data.minx_factory import MinxFactory
from pyminx.moves.mover_factory import MinxMoverFactory

class PGView:
    """ pygame view """
    
    def __init__(self, title: str):
        pygame.init()
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((1200,780))
        pygame.display.set_caption(title)
        self.bgcolor = (32,32,32)

        factory = MinxFactory()
        facto_mover = MinxMoverFactory()
        self.minx = factory.make(title)
        self.mover = facto_mover.make(title)
        
    def run(self):
        """ run view """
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
        """ display graphics """
        pass

    def _handle_events(self, event):
        """ handle events """
        pass
