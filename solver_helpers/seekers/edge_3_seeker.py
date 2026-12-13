""" edge 3 seeker 
@author: LucaGoubelle """
from pyrubik.data.cube import Cube
from solver_helpers.scanners.cube_3x3_scanner import Cube3x3Scanner


class Edge3Seeker:
    """ seek edge on 3x3 """

    def __init__(self):
        self.scanner = Cube3x3Scanner()
        
    def seek_edge_orient(self, cube: Cube, colors1: str, colors2: str) -> str:
        """ get the piece orientation """
        targeted_orient: str = ""
        edges: dict = self.cube_scanner.scan_edges(cube)
        for k, v in edges.items():
            if v==colors1 or v==colors2:
                targeted_orient = k
                break
        return targeted_orient
    
    def seek_edge(self, cube: Cube, posibilities: list[str]) -> str:
        """ seek an edge based on posibilities param, 
        return edge's infos """
        targeted_orient: str = ""
        targeted_color: str = ""
        edges: dict = self.scanner.scan_edges(cube)
        for k, v in edges.items():
            if v in posibilities:
                targeted_orient = k
                targeted_color = v
                break
        return targeted_orient+"::"+targeted_color
