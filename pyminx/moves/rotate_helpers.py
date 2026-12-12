""" rotate helpers 
@author: LucaGoubelle """
from copy import deepcopy


class RotateHelpers:
    """ rotate utils """
    
    def copy_face(self, face):
        """ return a deep copy of the provided face param """
        return deepcopy(face)
