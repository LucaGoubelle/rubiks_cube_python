""" mk rotate helpers """
from pyminx.data.models.master_kilominx import Face
from pyminx.moves.rotate_helpers import RotateHelpers

class MasterKilominxRotateHelpers(RotateHelpers):
    """
    master kilominx rotate helpers
    @author: LucaGoubelle
    """

    def gen_empty_face(self) -> Face:
        """
        generate an empty master-kilominx face
        @author: LucaGoubelle
        """
        return [[""] * 15, [""] * 5]
    
    def rotate(self, face: Face) -> Face:
        """ rotate face """
        new_face = self.gen_empty_face()
        
        new_face[0][0] = face[0][12]
        new_face[0][1] = face[0][13]
        new_face[0][2] = face[0][14]
        new_face[0][3] = face[0][0]
        new_face[0][4] = face[0][1]
        
        new_face[0][5] = face[0][2]
        new_face[0][6] = face[0][3]
        new_face[0][7] = face[0][4]
        new_face[0][8] = face[0][5]
        new_face[0][9] = face[0][6]
        
        new_face[0][10] = face[0][7]
        new_face[0][11] = face[0][8]
        new_face[0][12] = face[0][9]
        new_face[0][13] = face[0][10]
        new_face[0][14] = face[0][11]
        
        new_face[1][0] = face[1][4]
        new_face[1][1] = face[1][0]
        new_face[1][2] = face[1][1]
        new_face[1][3] = face[1][2]
        new_face[1][4] = face[1][3]
        
        return new_face
    
    def rotate_async(self, face: Face) -> Face:
        """ rotate face """
        new_face = self.gen_empty_face()
        
        new_face[0][0] = face[0][3]
        new_face[0][1] = face[0][4]
        new_face[0][2] = face[0][5]
        new_face[0][3] = face[0][6]
        new_face[0][4] = face[0][7]
        
        new_face[0][5] = face[0][8]
        new_face[0][6] = face[0][9]
        new_face[0][7] = face[0][10]
        new_face[0][8] = face[0][11]
        new_face[0][9] = face[0][12]
        
        new_face[0][10] = face[0][13]
        new_face[0][11] = face[0][14]
        new_face[0][12] = face[0][0]
        new_face[0][13] = face[0][1]
        new_face[0][14] = face[0][2]
        
        new_face[1][0] = face[1][1]
        new_face[1][1] = face[1][2]
        new_face[1][2] = face[1][3]
        new_face[1][3] = face[1][4]
        new_face[1][4] = face[1][0]
        
        return face

    def transfert(self, face: Face, new_face: Face) -> Face:
        """
        transfert a face on another face,
        element of newFace are ignored if empty string
        @author: LucaGoubelle
        """
        for i in range(len(face[0])):
            face[0][i] = new_face[0][i] if new_face[0][i] != "" else face[0][i]
        for j in range(len(face[1])):
            face[1][j] = new_face[1][j] if new_face[1][j] != "" else face[1][j]
        return face
