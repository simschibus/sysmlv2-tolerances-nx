class Tolerance:
    def __init__(self, name, id, kind, value, value_id, prefix='', gtz='') -> None:
        """ create new tolerance

        Parameters
        ----------
        name : str  
            name of tolerance
        id : str
            uuid of tolerance
        kind : str
            type of tolerance
        value : float
            tolerance value
        value_id : str
            uuid of sysml element defining tolerance value
        prefix : str
            prefix of tolerance (eg. diameter)
        gtz : str
            currently not supported
        """
        self._name = name
        self._id = id
        self._kind = kind
        self._value = value
        self._value_id = value_id
        self._prefix = prefix
        self._gtz = gtz
        self._binding = {
            "target_geofeat": "",   # uuid of geometric feature object
            "target": "",           # 'feat' or 'deri'
            "datum_geofeat": "",    # uuid of geometrc feature object
            "datum": "",            # 'feat' or 'deri'
        }

    def __str__(self) -> str:
        return f"\t\tTolerance: '{self._name}'; {self._kind}; t={self._value}; ({self._id})\n\t\t\ttarget: {self._binding['target']}, datum: {self._binding['datum']}"

    def to_dict(self) -> dict:
        """ return dict containing all information of tolerance
        
            Parameters
            ----------

            Returns
            -------
            dict
        """
        data = {
            "name": self._name,
            "id": self._id,
            "kind": self._kind,
            "value": self._value,
            "value_id": self._value_id,
            "prefix": self._prefix,
            "gtz": self._gtz,
            "binding": {
                "target_geofeat": self._binding["target_geofeat"],
                "target": self._binding["target"],
                "datum_geofeat": self._binding["datum_geofeat"],
                "datum": self._binding["datum"],
            }
        }
        return data

    def print_tolerance(self):
        """ print tolerance in given way
        
            Parameters
            ----------

            Returns
            -------
        """
        print(f"Tolerance: '{self._name}'; {self._kind}; t={self._value}; ({self._id})\n\t\ttarget: {self._binding['target']}, datum: {self._binding['datum']}\n\t\ttarget_feat: {self._binding['target_geofeat']}, datum_feat: {self._binding['datum_geofeat']}")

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
    def kind(self):
        return self._kind
    
    @kind.setter
    def kind(self, value):
        self._kind = value
    
    @property
    def prefix(self):
        return self._prefix
    
    @prefix.setter
    def prefix(self, value):
        self._prefix = value

    @property
    def value(self):
        return self._value
    
    @value.setter
    def value(self, value):
        self._value = value

    @property
    def value_id(self):
        return self._value_id
    
    @value.setter
    def value(self, value_id):
        self._value_id = value_id

    def set_binding(self, key, value):
        """ set new tolerance binding defined by key value pair

            Parameters
            ----------
            key : str
                "target_geofeat", "target", "datum_geofeat" or "datum"
            value : str
                new value to be stored at key

            Returns
            -------
        """
        self._binding[key] = value

    def get_binding(self, key):
        """ get tolerance binding at given key

            Parameters
            ----------
            key : str
                "target_geofeat", "target", "datum_geofeat" or "datum"

            Returns
            -------
            str
        """
        return self._binding[key]