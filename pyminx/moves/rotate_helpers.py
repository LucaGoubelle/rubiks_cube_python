""" rotate helpers """
from copy import deepcopy


class RotateHelpers:
    """
    rotate utils
    @author: LucaGoubelle
    """
    
    def copy_face(self, face):
        """
        return a deep copy of the provided face param
        @author: LucaGoubelle
        """
        return deepcopy(face)
