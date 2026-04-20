import logging

from classes.models.geometric_shape import GeometricShape as gs

class GeometricFeature:
    def __init__(self, name, id, shape) -> None:
        """ create new geometric feature
        
            Parameters
            ----------
            name : str
                name of geometric feature
            id : str
                uuid of geometric feature
            shape : GeometricShape
                spatial representaion of geometric feature

            Returns
            -------
        """
        self._name = name
        self._id = id
        self._shape = shape
        self._gf_datum_frame = ''
        self._tolerances = []

    def __str__(self) -> str:
        return f"GeometricFeature '{self._name}'; {self._shape}; ({self._id})"
    
    def to_dict(self, recursive=False) -> dict:
        """ return dict containing all information of geometric feature
        
            Parameters
            ----------
            recursive : bool
                if true, tolerance information is included

            Returns
            -------
            dict
        """
        data = {
            "name": self._name,
            "id": self._id,
            "shape": self._shape.to_dict(),
            "gf_datum_frame": self._gf_datum_frame.to_dict(),
            "tolerances": []
        }
        if(recursive):
            for t in self._tolerances:
                data["tolerances"].append(t.to_dict())
        return data

    def print_geometric_feature(self):
        """ print geometric feature in given way
        
            Parameters
            ----------

            Returns
            -------
        """
        print(self)
        for t in self._tolerances:
            print(t)

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value

    @property
    def id(self):
        return self._id
    
    @id.setter
    def id(self, value):
        self._id = value

    @property
    def shape(self):
        return self._shape
    
    @shape.setter
    def shape(self, value):
        self._shape = value

    @property
    def gf_datum_frame(self):
        return self._gf_datum_frame
    
    @gf_datum_frame.setter
    def gf_datum_frame(self, value):
        self._gf_datum_frame = value

    def add_tolerance(self, tolerance):
        """ add new tolerance to list of 
            tolerances of this geometric feature

            Parameters
            ----------
            tolerance : Tolerance
                tolerance to be added

            Returns
            -------
            None
        """
        self._tolerances.append(tolerance)
        return

    def get_tolerances(self):
        """ get list of all tolerances of this geometric feature

            Parameters
            ----------

            Returns
            -------
            list<Tolerance>
        """
        return self._tolerances

    def get_tolerance_at_index(self, index):
        """ get tolerance at certain list index
        
            Parameters
            ----------
            index : int
                index of interest
            
            Returns
            -------
            Tolerance or int (if failure)
        """
        if index < len(self._tolerances):
            return self._tolerances[index]
        else:
            logging.warning(f"GeometricFeature '{self._name}': index out of bounds tolerances")
            return -1    
        
    def get_tolerance_by_name(self, name):
        """ get tolerance by certain name
        
            Parameters
            ----------
            name : str
                name of searched tolerance
            
            Returns
            -------
            Tolerance or int (if failure)
        """
        
        for t in self._tolerances:
            if t.name.upper() == name.upper():
                return t
        
        logging.warning(f"Tolerance '{name}' not found in geometric feature '{self.name}'")
        return -1    