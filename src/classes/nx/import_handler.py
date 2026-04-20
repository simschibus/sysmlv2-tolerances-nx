import json
import logging

from classes.models.component import Component
from classes.models.geometric_feature import GeometricFeature
from classes.models.geometric_shape import *
from classes.models.coordinate_frame import CoordinateFrame
from classes.models.tolerance import Tolerance

class ImportHandler():
    def __init__(self) -> None:
        self._data = ''

    def open_file(self, file):
        """ imports json data from file which was previously
            exported using sysml client and sets it to
            attribute data

        Parameters
        ----------
        file : str
            path of file 
        
        Returns
        -------
        None
        """
        with open(file, 'r') as f:
            data = json.load(f)
        self._data = data
        return

    def assign_project_id(self, sysml_data):
        """ reads project_id from imported data set

        Parameters
        ----------
        sysml_data : Object<SysMLData>
            object where all data gets stored 
        
        Returns
        -------
        None
        """
        sysml_data.project_id = self._data['project_id']
        return
    
    def assign_commit_id(self, sysml_data):
        """ reads commit_id from imported data set

        Parameters
        ----------
        sysml_data : Object<SysMLData>
            object where all data gets stored 
        
        Returns
        -------
        None
        """
        sysml_data.commit_id = self._data['commit_id']
        return
    
    def read_component(self, sysml_data):
        """ reads component from imported data set

        Parameters
        ----------
        sysml_data : Object<SysMLData>
            object where all data gets stored 
        
        Returns
        -------
        None
        """
        component_data = self._data["component"]
        envelope = self.read_geometric_shape(data=component_data["envelope"])
        c = Component(name=component_data["name"], id=component_data["id"], envelope=envelope)
        c.metadata = component_data["metadata"]
        c.c_datum_frame = self.read_coordinate_frame(data=component_data["c_datum_frame"])
        
        for gf in component_data["geometric_features"]:
            logging.info("found geometric feature %s", gf["name"])
            c.add_geometric_feature(gf = self.read_geometric_feature(data=gf))

        sysml_data.component = c
        return
    
    def read_geometric_feature(self, data):
        """ reads geometric feature from imported data set

        Parameters
        ----------
        data : dict
            dictionary containing all necessary information
            defining geometric feature
                
        Returns
        -------
        GeometricFeature
        """

        shape = self.read_geometric_shape(data=data["shape"])
        gf = GeometricFeature(name=data["name"], id=data["id"], shape=shape)
        gf.gf_datum_frame = self.read_coordinate_frame(data=data["gf_datum_frame"])

        for t in data["tolerances"]:
            gf.add_tolerance(tolerance=self.read_tolerance(data=t))

        # assign tolerance bindings

        return gf
    
    def read_tolerance(self, data):
        """ reads tolerance information from imported data set

        Parameters
        ----------
        data : dict
            dictionary containing all necessary information
            defining tolerance
                
        Returns
        -------
        Tolerance
        """

        logging.info("found tolerance %s", data["name"])

        tol =  Tolerance(name=data["name"],
                        id=data["id"],
                        kind=data["kind"],
                        value=data["value"],
                        value_id=data["value_id"],
                        prefix=data["prefix"],
                        gtz=data["gtz"])

        data = data["binding"]

        tol.set_binding(key="target_geofeat", value=data["target_geofeat"])
        tol.set_binding(key="target", value=data["target"])
        tol.set_binding(key="datum_geofeat", value=data["datum_geofeat"])
        tol.set_binding(key="datum", value=data["datum"])

        logging.info(tol)

        return tol


    def read_geometric_shape(self, data):
        """ reads geometric shape from imported data set

        Parameters
        ----------
        data : dict
            dictionary containing all necessary information
            defining geometric shape
                
        Returns
        -------
        GeometricShape
        """
        
        shape = None
        id = data["id"]
        is_envelope = data["is_envelope"]

        if data["shape"] == "Circle":
            shape = Circle(id=id, shape="Circle", is_envelope=is_envelope, radius=data["radius"])
        elif data["shape"] == "Cylinder":
            shape = Cylinder(id=id, shape="Cylinder", is_envelope=is_envelope, radius=data["radius"], height=data["height"])
        elif data["shape"] == "Rectangle":
            shape = Rectangle(id=id, shape="Rectangle", is_envelope=is_envelope, length=data["length"], width=data["width"])
        elif data["shape"] == "Box":
            shape = Box(id=id, shape="Box", is_envelope=is_envelope, length=data["length"], width=data["width"], height=data["height"])
        else:
            logging.error("unknown shape: %s", data["shape"])

        return shape

    def read_coordinate_frame(self, data):
        """ reads coordinate frame from imported data set

        Parameters
        ----------
        data : dict
            dictionary containing all necessary information
            defining coordinate frame
                
        Returns
        -------
        CoordinateFrame
        """
        id = data["id"]
        if id == '':
            logging.warning("coordinate frame has no id")
        
        source = data["source"]
        if source == '':
            logging.info(f"coordinate frame {id} has no source")
        
        rotation = data["rotation"]
        if len(rotation) == 0: 
            logging.info(f"coordinate frame {id} has no rotation matrix")
        elif len(rotation) < 9:
            logging.warning(f"coordinate frame {id} has uncomplete rotation matrix")

        translation = data["translation"]
        if len(translation) == 0: 
            logging.info(f"coordinate frame {id} has no translation vector")
        elif len(translation) < 3:
            logging.warning(f"coordinate frame {id} has uncomplete translation vector")

        cf = CoordinateFrame()
        cf.id = id
        cf.source = source
        cf.set_rotation(rot = rotation)
        cf.set_translation(trans = translation)
        return cf
