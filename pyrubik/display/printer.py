""" print a cube on console
@author: LucaGoubelle """
from pyrubik.display.ansi_colors import HMAP_COLOR
from pyrubik.data.cube import Cube
from pyrubik.exceptions.cube_printer_exception import CubePrinterException

Row = list[str]

class CubePrinter:
    """ print a cube on console """

    def print_cube(self, cube: Cube) -> None:
        """ print a cube object on the console,
        raise a CubePrinterException if wrong parametters """
        try:
            content: list[str] = []
            for row in cube.up:
                content.append(self._print_up_down(row))
            for i in range(len(cube.front)):
                content.append(self._print_lfrb(cube.left[i], cube.front[i], cube.right[i], cube.back[i]))
            for row in cube.down:
                content.append(self._print_up_down(row))
            print("".join(content))
            del content
        except Exception as exc:
            raise CubePrinterException() from exc

    def _print_up_down(self, row: Row) -> str:
        """ print row up / down """
        content: list[str] = []
        for _ in row:
            content.append(" ")
        for elem in row:
            content.append(HMAP_COLOR[elem])
        content.append("\n")
        return "".join(content)

    def _print_lfrb(self, 
        row_l: Row, row_f: Row, row_r: Row, row_b: Row
    ) -> str:
        """ print row left / right / front / back """
        content: list[str] = []
        for elem in row_l:
            content.append(HMAP_COLOR[elem])
        for elem in row_f:
            content.append(HMAP_COLOR[elem])
        for elem in row_r:
            content.append(HMAP_COLOR[elem])
        for elem in row_b:
            content.append(HMAP_COLOR[elem])
        content.append("\n")
        return "".join(content)
