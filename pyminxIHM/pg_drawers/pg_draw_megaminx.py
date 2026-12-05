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
        self._draw_sticker(screen, face[0][0], [[56,40], [64,50], [50,71], [43,61]])
        self._draw_sticker(screen, face[0][1], [[67,52], [70,56], [60,83], [52,74]])
        self._draw_sticker(screen, face[0][2], [[72,58], [81,68], [71,98], [62,87]])
        self._draw_sticker(screen, face[0][3], [[60,93], [69,105], [67,114], [52,120]])
        self._draw_sticker(screen, face[0][4], [[64,122], [55,151], [41,156], [50,127]])
        
        self._draw_sticker(screen, face[0][5], [[46,129], [38,158], [33,159], [34,133]])
        self._draw_sticker(screen, face[0][6], [[31,135], [31,160], [18,165], [19,140]])
        self._draw_sticker(screen, face[0][7], [[31,107], [31,129], [19,134], [19,126]])
        self._draw_sticker(screen, face[0][8], [[32,79], [32,101], [20,120], [20,98]])
        self._draw_sticker(screen, face[0][9], [[39,67], [48,77], [35,96], [35,73]])
        
        self._draw_sticker(screen, face[1][0], [[49,79], [59,91], [49,121], [34,128], [34,101]])

    def _draw_right(self, screen, face):
        self._draw_sticker(screen, face[0][0], [[176,66], [183,56], [193,84], [186,95]])
        self._draw_sticker(screen, face[0][1], [[184,53], [187,50], [201,71], [194,82]])
        self._draw_sticker(screen, face[0][2], [[188,47], [194,38], [207,59], [201,69]])
        self._draw_sticker(screen, face[0][3], [[211,64], [215,70], [216,93], [204,74]])
        self._draw_sticker(screen, face[0][4], [[217,76], [228,94], [231,116], [219,97]])
        
        self._draw_sticker(screen, face[0][5], [[220,103], [232,122], [233,130], [222,125]])
        self._draw_sticker(screen, face[0][6], [[223,131], [233,136], [236,161], [225,156]])
        self._draw_sticker(screen, face[0][7], [[210,126], [220,130], [222,155], [219,153]])
        self._draw_sticker(screen, face[0][8], [[194,119], [207,124], [216,153], [204,148]])
        self._draw_sticker(screen, face[0][9], [[195,91], [204,117], [192,112], [189,102]])
        
        self._draw_sticker(screen, face[1][0], [[196,88], [203,76], [217,98], [220,124], [207,118]])

    def _draw_down_left(self, screen, face):
        self._draw_sticker(screen, face[0][0], [[57,157], [82,174], [67,179], [43,162]])
        self._draw_sticker(screen, face[0][1], [[89,179], [96,184], [96,199], [74,183]])
        self._draw_sticker(screen, face[0][2], [[103,189], [128,206], [127,220], [103,204]])
        self._draw_sticker(screen, face[0][3], [[103,207], [127,224], [127,228], [103,220]])
        self._draw_sticker(screen, face[0][4], [[103,223], [127,231], [127,244], [103,235]])
        
        self._draw_sticker(screen, face[0][5], [[97,221], [97,233], [89,231], [75,213]])
        self._draw_sticker(screen, face[0][6], [[48,204], [70,212], [84,228], [62,221]])
        self._draw_sticker(screen, face[0][7], [[52,189], [66,207], [44,200], [38,194]])
        self._draw_sticker(screen, face[0][8], [[32,165], [49,185], [35,188], [20,170]])
        self._draw_sticker(screen, face[0][9], [[36,164], [40,163], [64,180], [52,184]])
        
        self._draw_sticker(screen, face[1][0], [[70,184], [97,203], [97,217], [71,209], [55,189]])

    def _draw_down_right(self, screen, face):
        self._draw_sticker(screen, face[0][0], [[204, 153], [215, 158], [191,177], [178,172]])
        self._draw_sticker(screen, face[0][1], [[218, 159], [222, 161], [205,181], [194,177]])
        self._draw_sticker(screen, face[0][2], [[224, 161], [234, 165], [219,185], [208,181]])
        self._draw_sticker(screen, face[0][3], [[204, 186], [215, 189], [210,196], [190,204]])
        self._draw_sticker(screen, face[0][4], [[186, 209], [206, 200], [191,218], [172,226]])
        
        self._draw_sticker(screen, face[0][5], [[181, 211], [167,229], [160,231], [161,219]])
        self._draw_sticker(screen, face[0][6], [[133, 231], [155,222], [154,234], [132,243]])
        self._draw_sticker(screen, face[0][7], [[133, 223], [157,206], [156,218], [133,228]])
        self._draw_sticker(screen, face[0][8], [[134, 206], [158,188], [157,202], [133,220]])
        self._draw_sticker(screen, face[0][9], [[172, 177], [186,181], [163,197], [165,183]])
        
        self._draw_sticker(screen, face[1][0], [[189, 181], [201, 185], [184, 207], [161, 216], [162, 202]])
