""" draw kilominx 
@author: LucaGoubelle """
from pyminxIHM.helpers.graphic_config_importer import GraphicConfigImporter
from pyminxIHM.pg_drawers.minx_pg_drawer import MinxPGDrawer

class PGKilominxDrawer(MinxPGDrawer):
    """ draw kilominx """

    def __init__(self):
        self.polygons_config = GraphicConfigImporter().load("res/configs/graphics/kilominx_graphics.json")
        
    def _draw_up(self, screen, face):
        for i in range(len(self.polygons_config["up_polygons"])):
            self._draw_sticker(screen, face[i], self.polygons_config["up_polygons"][i])
    
    def _draw_front(self, screen, face):
        for i in range(len(self.polygons_config["front_polygons"])):
            self._draw_sticker(screen, face[i], self.polygons_config["front_polygons"][i])
    
    def _draw_left(self, screen, face):
        for i in range(len(self.polygons_config["left_polygons"])):
            self._draw_sticker(screen, face[i], self.polygons_config["left_polygons"][i])
    
    def _draw_right(self, screen, face):
        for i in range(len(self.polygons_config["right_polygons"])):
            self._draw_sticker(screen, face[i], self.polygons_config["right_polygons"][i])
    
    def _draw_down_left(self, screen, face):
        for i in range(len(self.polygons_config["downLeft_polygons"])):
            self._draw_sticker(screen, face[i], self.polygons_config["downLeft_polygons"][i])
    
    def _draw_down_right(self, screen, face):
        for i in range(len(self.polygons_config["downRight_polygons"])):
            self._draw_sticker(screen, face[i], self.polygons_config["downRight_polygons"][i])
