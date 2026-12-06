""" pygame master kilominx drawer """
from pyminxIHM.helpers.graphic_config_importer import GraphicConfigImporter
from pyminxIHM.pg_drawers.minx_pg_drawer import MinxPGDrawer


class PGMasterKilominxDrawer(MinxPGDrawer):
    """ pygame master kilominx drawer """
    
    def __init__(self):
        self.polygons_config = GraphicConfigImporter().load("res/configs/graphics/mk_graphics.json")

    def _draw_body(self, screen):
        pass
    
    def _draw_front(self, screen, face):
        for i in range(len(self.polygons_config["front_polygons"][0])):
            self._draw_sticker(screen, face[0][i], self.polygons_config["front_polygons"][0][i])
        for i in range(len(self.polygons_config["front_polygons"][1])):
            self._draw_sticker(screen, face[1][i], self.polygons_config["front_polygons"][1][i])

    def _draw_up(self, screen, face):
        for i in range(len(self.polygons_config["up_polygons"][0])):
            self._draw_sticker(screen, face[0][i], self.polygons_config["up_polygons"][0][i])
        for i in range(len(self.polygons_config["up_polygons"][1])):
            self._draw_sticker(screen, face[1][i], self.polygons_config["up_polygons"][1][i])

    def _draw_left(self, screen, face):
        for i in range(len(self.polygons_config["left_polygons"][0])):
            self._draw_sticker(screen, face[0][i], self.polygons_config["left_polygons"][0][i])
        for i in range(len(self.polygons_config["left_polygons"][1])):
            self._draw_sticker(screen, face[1][i], self.polygons_config["left_polygons"][1][i])
            
    def _draw_right(self, screen, face):
        for i in range(len(self.polygons_config["right_polygons"][0])):
            self._draw_sticker(screen, face[0][i], self.polygons_config["right_polygons"][0][i])
        for i in range(len(self.polygons_config["right_polygons"][1])):
            self._draw_sticker(screen, face[1][i], self.polygons_config["right_polygons"][1][i])

    def _draw_down_left(self, screen, face):
        for i in range(len(self.polygons_config["downLeft_polygons"][0])):
            self._draw_sticker(screen, face[0][i], self.polygons_config["downLeft_polygons"][0][i])
        for i in range(len(self.polygons_config["downLeft_polygons"][1])):
            self._draw_sticker(screen, face[1][i], self.polygons_config["downLeft_polygons"][1][i])
    
    def _draw_down_right(self, screen, face):
        for i in range(len(self.polygons_config["downRight_polygons"][0])):
            self._draw_sticker(screen, face[0][i], self.polygons_config["downRight_polygons"][0][i])
        for i in range(len(self.polygons_config["downRight_polygons"][1])):
            self._draw_sticker(screen, face[1][i], self.polygons_config["downRight_polygons"][1][i])
