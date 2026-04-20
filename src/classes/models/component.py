import logging

class Component:
    def __init__(self, name, id, envelope) -> None:
        """ create new component
        
            Parameters
            ----------
            name : str
                name of component
            id : str
                uuid of component
            envelope : GeometricShape
                bounding box of component

            Returns
            -------
        """
        self._name = name
        self._id = id
        self._envelope = envelope
        self._metadata = ''
        self._c_datum_frame = ''
        self._geometric_features = []

    def to_dict(self) -> dict:
        """ return dict containing all information of component
        
            Parameters
            ----------

            Returns
            -------
            dict
        """
        data = {
            "name": self._name,
            "id": self._id,
            "envelope": self._envelope.to_dict(),
            "metadata": self._metadata,
            "c_datum_frame": self._c_datum_frame.to_dict(),
            "geometric_features": []
        }

        for g in self._geometric_features:
            data["geometric_features"].append(g.to_dict(recursive=True))
        return data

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
    def metadata(self):
        return self._metadata
    
    @metadata.setter
    def metadata(self, value):
        self._metadata = value

    @property
    def c_datum_frame(self):
        return self._c_datum_frame
    
    @c_datum_frame.setter
    def c_datum_frame(self, value):
        self._c_datum_frame = value

    def add_geometric_feature(self, gf):
        """ add new geometric feature to list of
            geometric features of this component

            Parameters
            ----------
            gf : GeometricFeature
                geometric feature to be added

            Returns
            -------
            None
        """
        self._geometric_features.append(gf)
        return
    
    def get_geometric_features(self):
        """ get list of all geometric features of this component
        
            Parameters
            ----------

            Returns
            -------
            list<GeometricFeature>
        """
        return self._geometric_features
    
    def get_geometric_feature_at_index(self, index):
        """ get geometric feature at certain list index
        
            Parameters
            ----------
            index : int
                index of interest

            Returns
            -------
            GeometricFeature or int (if failure)
        """
        if index < len(self._geometric_features):
            return self._geometric_features[index]
        else:
            logging.warning(f"Component '{self._name}': index out of bounds geometric_features")
            return -1        
        
    def get_geometric_feature_by_id(self, geometric_feature_id):
        """ get geometric feature matching given uuid
        
            Parameters
            ----------
            geometric_feature_id : str
                uuid of geometric feature of interest

            Returns
            -------
            GeometricFeature or int (if failure)
        """
        for idx, gf in enumerate(self._geometric_features):
            if gf.id == geometric_feature_id:
                return gf
        else:
            logging.warning(f"Component '{self._name}': no geometric feature with id '{geometric_feature_id}' found")
            return -1

    def print_component(self):
        """ print component in given way
        
            Parameters
            ----------

            Returns
            -------
        """
        print(f"Component '{self._name}'; {self._envelope}")
        for gf in self._geometric_features:
            print("\t", end="")
            gf.print_geometric_feature()