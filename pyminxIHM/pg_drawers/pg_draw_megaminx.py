""" draw megaminx """
from pyminxIHM.pg_drawers.minx_pg_drawer import MinxPGDrawer

class PGMegaminxDrawer(MinxPGDrawer):
    """ draw megaminx """

    def draw(self, screen, minx):
        self._draw_body(screen)
        self._draw_up(screen, minx.up)
        self._draw_front(screen, minx.front)
        self._draw_left(screen, minx.left)
        self._draw_right(screen, minx.right)
        self._draw_down_left(screen, minx.down_left)
        self._draw_down_right(screen, minx.down_right)

    def _draw_body(self, screen):
        self._draw_sticker(screen, "black",[
            (123, 20), (193, 35), (230, 94), (237, 164), (192, 219),
            (129, 246), (61, 222), (17, 169), (19, 97), (57, 37)
        ])
    
    def _draw_up(self, screen, face):
        self._draw_sticker(screen, face[0][0], [(123,21), (146,26), (125,31), (102,26)])
        self._draw_sticker(screen, face[0][1], [(151,26), (159,29), (152,38), (130,32)])
        self._draw_sticker(screen, face[0][2], [(166,29), (190,35), (183,45), (158,39)])
        self._draw_sticker(screen, face[0][3], [(157,41), (182,47), (180,50), (150,50)])
        self._draw_sticker(screen, face[0][4], [(148,53), (178,53), (172,63), (141,63)])

        self._draw_sticker(screen, face[0][5], [(113,53), (141,53), (133,64), (123,64)])
        self._draw_sticker(screen, face[0][6], [(76,54), (106,54), (116,64), (85,65)])
        self._draw_sticker(screen, face[0][7], [(94,42), (103,51), (74,52), [71,48]])
        self._draw_sticker(screen, face[0][8], [(83,31), (92,40), (69,46), (60,37)])
        self._draw_sticker(screen, face[0][9], [(97,27), (119,33), (98,38), (89,29)])

        self._draw_sticker(screen, face[1][0], [(125,33), (151,39), (143,51), (110,51), (100,40)])

    def _draw_front(self, screen, face):
        self._draw_sticker(screen, face[0][0], [[85,69], [117,69], [107,99], [76,99]])
        self._draw_sticker(screen, face[0][1], [[124,68], [133,68], [144,98], [114,98]])
        self._draw_sticker(screen, face[0][2], [[140,68], [172,68], [182,98], [150,98]])
        self._draw_sticker(screen, face[0][3], [[153,104], [185,104], [188,113], [163,132]])
        self._draw_sticker(screen, face[0][4], [[190,120], [201,150], [175,169], [165,139]])

        self._draw_sticker(screen, face[0][5], [[159,143], [170,173], [162,179], [136,161]])
        self._draw_sticker(screen, face[0][6], [[131,165], [157,184], [131,203], [105,185]])
        self._draw_sticker(screen, face[0][7], [[125,161], [100,181], [91,175], [101,144]])
        self._draw_sticker(screen, face[0][8], [[95,141], [85,171], [59,152], [69,122]])
        self._draw_sticker(screen, face[0][9], [[74,106], [106,105], [97,134], [71,115]])

        self._draw_sticker(screen, face[1][0], [[112,105], [146,104], [158,136], [130,157], [102,137]])

    def _draw_left(self, screen, face):
        pass

    def _draw_right(self, screen, face):
        pass

    def _draw_down_left(self, screen, face):
        pass

    def _draw_down_right(self, screen, face):
        pass
