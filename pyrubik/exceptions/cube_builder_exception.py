""" cube builder exception 
@author: LucaGoubelle """

class CubeBuilderException(Exception):
    """ cube builder exception """

    def __init__(self):
        super().__init__("ERR: invalid size argument...")
