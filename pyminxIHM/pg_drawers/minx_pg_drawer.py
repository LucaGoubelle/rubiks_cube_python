""" minxs pg drawer
@author: LucaGoubelle """
import pygame

class MinxPGDrawer:
    """ Minx PG drawer """
    
    def draw(self, screen, minx):
        self._draw_body(screen)
        self._draw_up(screen, minx.up)
        self._draw_front(screen, minx.front)
        self._draw_left(screen, minx.left)
        self._draw_right(screen, minx.right)
        self._draw_down_left(screen, minx.down_left)
        self._draw_down_right(screen, minx.down_right)

    def _draw_sticker(self, screen, elem, pts):
        """ draw sticker with pygame """
        pygame.draw.polygon(screen, elem, pts)
        pygame.draw.polygon(screen, (0,0,0), pts, 3)

    def _draw_body(self, screen): 
        """ draw shape of puzzle """
        pass
