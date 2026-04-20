import logging

class GeometricShape:
    def __init__(self, id, shape, is_envelope) -> None:
        """ create new geometric shape
            do not use this class directly but use heir to this class

            Parameters
            ----------
            id : str
                uuid of geometric shape
            shape : str
                name of shape 
            is_envelope : boolean
                if true, geometric shape is considered as bounding box

            Returns
            -------
        """
        self._id = id
        self.shape = shape
        self.is_envelope = is_envelope
        self._nx_shape = None           # link to nx shape object
        self._nx_derived_datum = None   # link to derived datum in nx (pmi)
        self._nx_feature_datum = None   # link to feature datum in nx (pmi)
        
    def to_dict(self) -> dict:
        """ return dict containing all information of geometric shape

            Parameters
            ----------

            Returns
            -------
            dict
        """
        return {
            "id": self.id,
            "shape": self.shape,
            "is_envelope": self.is_envelope
        }

    @property
    def id(self):
        return self.id
    
    @id.setter
    def id(self, value):
        self.id = value

    def setShape(self, shape):
        """ set new shape name
        
            Parameters
            ----------
            shape : str
                new name of shape

            Returns
            -------
        """
        self.shape = shape

    def setIsEnvelope(self, is_envelope):
        """ set new value for is_envelope
        
            Parameters
            ----------
            is_envelope : bool
                if true, geometric shape is considered as bounding box
            
            Returns
            -------
        """
        self.is_envelope = is_envelope

    def getShape(self):
        """ get shape name 

            Parameters
            ----------

            Returns
            -------
            str
        """
        return self.shape

    def createShape(self):
        """ do not use - obsolete """
        pass

    @property
    def nx_shape(self):
        return self._nx_shape
    
    @nx_shape.setter
    def nx_shape(self, value):
        logging.info("set nx_shape to object of type: %s", type(value))
        self._nx_shape = value

    @property
    def nx_derived_datum(self):
        return self._nx_derived_datum
    
    @nx_derived_datum.setter
    def nx_derived_datum(self, value):
        self._nx_derived_datum = value

    @property
    def nx_feature_datum(self):
        return self._nx_feature_datum
    
    @nx_feature_datum.setter
    def nx_feature_datum(self, value):
        self._nx_feature_datum = value


class Circle(GeometricShape):
    def __init__(self, id, shape, is_envelope, radius) -> None:
        """ create new circle shape

            Parameters
            ----------
            id : str
                uuid of circle
            shape : str
                name of shape 
            is_envelope : boolean
                if true, circle is considered as bounding box
            radius : float
                radius of circle
                
            Returns
            -------
        """
        super().__init__(id, shape, is_envelope)
        self.radius = radius

    def __str__(self) -> str:
        return f"{self.shape}: r={self.radius} mm"
    
    def to_dict(self) -> dict:
        """ return dict containing all information of circle

            Parameters
            ----------

            Returns
            -------
            dict
        """
        data = super().to_dict()
        data["radius"] = self.radius
        return data

    def setRadius(self, radius):
        """ set new radius 

            Parameters
            ----------
            radius : float
                new radius value
            
            Returns
            -------
        """
        self.radius = radius


class Cylinder(Circle):
    def __init__(self, id, shape, is_envelope, radius, height) -> None:
        """ create new cylinder shape

            Parameters
            ----------
            id : str
                uuid of cylinder
            shape : str
                name of shape 
            is_envelope : boolean
                if true, cylinder is considered as bounding box
            radius : float
                radius of cylinder
            height : float
                height of cylinder
                
            Returns
            -------
        """
        super().__init__(id, shape, is_envelope, radius)
        self.height = height

    def __str__(self) -> str:
        return f"{self.shape}: r={self.radius} mm, h={self.height} mm"
    
    def to_dict(self) -> dict:
        """ return dict containing all information of cylinder

            Parameters
            ----------

            Returns
            -------
            dict
        """
        data = super().to_dict()
        data["height"] = self.height
        return data

    def setHeight(self, height):
        """ set new height 

            Parameters
            ----------
            height : float
                new height value
            
            Returns
            -------
        """
        self.height = height


class Rectangle(GeometricShape):
    def __init__(self, id, shape, is_envelope, length, width) -> None:
        """ create new rectangle shape

            Parameters
            ----------
            id : str
                uuid of rectangle
            shape : str
                name of shape 
            is_envelope : boolean
                if true, rectangle is considered as bounding box
            length : float
                length of rectangle
            width : float
                width of rectangle
                
            Returns
            -------
        """
        super().__init__(id, shape, is_envelope)
        self.length = length
        self.width = width

    def __str__(self) -> str:
        return f"{self.shape}: l={self.length} mm, w={self.width} mm"
    
    def to_dict(self) -> dict:
        """ return dict containing all information of rectangle

            Parameters
            ----------

            Returns
            -------
            dict
        """
        data = super().to_dict()
        data["length"] = self.length
        data["width"] = self.width
        return data
    
    def setLength(self, length):
        """ set new length 

            Parameters
            ----------
            length : float
                new length value
            
            Returns
            -------
        """
        self.length = length

    def setWidth(self, width):
        """ set new width 

            Parameters
            ----------
            width : float
                new width value
            
            Returns
            -------
        """
        self.width = width


class Box(Rectangle):
    def __init__(self, id, shape, is_envelope, length, width, height) -> None:
        """ create new box shape

            Parameters
            ----------
            id : str
                uuid of box
            shape : str
                name of shape 
            is_envelope : boolean
                if true, box is considered as bounding box
            length : float
                length of box
            width : float
                width of box
            height : float
                height of box
                
            Returns
            -------
        """
        super().__init__(id, shape, is_envelope, length, width)
        self.height = height

    def __str__(self) -> str:
        return f"{self.shape}: l={self.length} mm, w={self.width} mm, h={self.height} mm"

    def to_dict(self) -> dict:
        """ return dict containing all information of box

            Parameters
            ----------

            Returns
            -------
            dict
        """
        data = super().to_dict()
        data["height"] = self.height
        return data
    
    def setHeight(self, height):
        """ set new height 

            Parameters
            ----------
            height : float
                new height value
            
            Returns
            -------
        """
        self.height = height