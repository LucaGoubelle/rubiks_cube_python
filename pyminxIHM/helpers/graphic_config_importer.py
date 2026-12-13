""" graphic config importer 
@author: LucaGoubelle """
import json
from typing import Any

class GraphicConfigImporter:
    """ graphic config importer """

    def load(self, filepath: str) -> Any:
        """ load config """
        with open(filepath, "r") as f:
            data = json.load(f)
        return data
