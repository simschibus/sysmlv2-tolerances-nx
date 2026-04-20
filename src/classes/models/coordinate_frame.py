import logging

class CoordinateFrame():
    def __init__(self) -> None:
        """ create new coordinate frame
        
            Parameters
            ----------

            Returns
            -------
        """
        self._id = ''
        self._source = ''
        self._rotation = []
        self._translation = []
        self._nx_cs = None

    def to_dict(self) -> dict:
        """ return dict containing all information of coordinate frame
        
            Parameters
            ----------

            Returns
            -------
            dict
        """
        data = {
            "id": self._id,
        }
        if (type(self._source) is not str):
            data["source"] = self.source.id
        else:
            data["source"] = ""

        data["rotation"] = self._rotation
        data["translation"] = self._translation
        return data

    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self, value):
        self._id = value

    @property
    def source(self):
        return self._source
    
    @source.setter
    def source(self, value):
        self._source = value

    def get_rotation(self):
        """ get rotation matrix component of coordinate frame
            matrix as list in row-based manner
        
            Parameters
            ----------

            Returns
            -------
            list<float>
        """
        return self._rotation
    
    def set_rotation(self, rot):
        """ set rotation matrix component of coordinate frame
            use list for matrix in row-based manner
        
            Parameters
            ----------
            rot : list
                new rotation matrix

            Returns
            -------
        """
        self._rotation = rot

    def get_translation(self):
        """ get translation vector component of coordinate frame
            vector as list in row-based manner

            Parameters
            ----------

            Returns
            -------
            list<float>
        """
        return self._translation
    
    def set_translation(self, trans):
        """ set translation vector of coordinate frame
            use list for vector in row-based manner

            Parameters
            ----------
            trans : list
                new translation vector
            
            Returns
            -------
        """
        self._translation = trans

    @property
    def nx_cs(self):
        return self._nx_cs
    
    @nx_cs.setter
    def nx_cs(self, value):
        self._nx_cs = value

    def print_coord_frame(self):
        """ print coordinate frame in given way
        
            Parameters
            ----------

            Returns
            -------
        """
        print(f"Coordinate Frame '{self._id}'")
        try:
            print(f"\tsource: {self._source.id}")
        except:
            print("\tsource: no id")
        print(f"\trotation: {self._rotation}")
        print(f"\ttranslation: {self._translation}")