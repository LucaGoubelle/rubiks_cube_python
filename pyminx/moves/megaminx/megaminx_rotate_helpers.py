""" megaminx rotate helpers """
from pyminx.data.models.megaminx import Face
from pyminx.moves.rotate_helpers import RotateHelpers

class MegaminxRotateHelper(RotateHelpers):
    """
    megaminx rotate helper
    @author: LucaGoubelle
    """
    
    def gen_empty_face(self) -> Face:
        """
        generate an empty megaminx face
        @author: LucaGoubelle
        """
        return [[""] * 10, [""]]
    
    def rotate(self, face: Face) -> Face:
        """
        rotate a face clockwise
        @author: LucaGoubelle
        """
        new_face: Face = self.gen_empty_face()
        
        new_face[0][0] = face[0][8]
        new_face[0][1] = face[0][9]
        new_face[0][2] = face[0][0]
        new_face[0][3] = face[0][1]
        new_face[0][4] = face[0][2]
        new_face[0][5] = face[0][3]
        new_face[0][6] = face[0][4]
        new_face[0][7] = face[0][5]
        new_face[0][8] = face[0][6]
        new_face[0][9] = face[0][7]
        
        new_face[1][0] = face[1][0]
        
        return new_face
    
    def rotate_async(self, face: Face) -> Face:
        """
        rotate a face counter-clockwise
        @author: LucaGoubelle
        """
        new_face: Face = self.gen_empty_face()
        
        new_face[0][0] = face[0][2]
        new_face[0][1] = face[0][3]
        new_face[0][2] = face[0][4]
        new_face[0][3] = face[0][5]
        new_face[0][4] = face[0][6]
        new_face[0][5] = face[0][7]
        new_face[0][6] = face[0][8]
        new_face[0][7] = face[0][9]
        new_face[0][8] = face[0][0]
        new_face[0][9] = face[0][1]
        
        new_face[1][0] = face[1][0]
        
        return new_face
    
    def rotate_twice(self, face: Face) -> Face:
        """

        @author: LucaGoubelle
        """
        for _ in range(2):
            face = self.rotate(face)
        return face
    
    def rotate_twice_async(self, face: Face) -> Face:
        """

        @author: LucaGoubelle
        """
        for _ in range(2):
            face = self.rotate_async(face)
        return face
    
    def rotate_three(self, face: Face) -> Face:
        """

        @author: LucaGoubelle
        """
        for _ in range(3):
            face = self.rotate(face)
        return face
    
    def rotate_three_async(self, face: Face) -> Face:
        """

        @author: LucaGoubelle
        """
        for _ in range(3):
            face = self.rotate_async(face)
        return face
    
    def transfert(self, face: Face, new_face: Face) -> Face:
        """
        transfert a face on another face
        @author: LucaGoubelle
        """
        size_round1: int = len(face[0])
        for i in range(size_round1):
            face[0][i] = new_face[0][i] if new_face[0][i] else face[0][i]
        face[1][0] = new_face[1][0] if new_face[1][0] else face[1][0]
        return face
