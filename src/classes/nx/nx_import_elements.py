import logging

import NXOpen

from classes.nx.nx_coord_frame import NXCoordFrame
from classes.nx.nx_sketches import NXSketch
from classes.nx.nx_surfaces import NXSurfaces
from classes.nx.nx_tolerance import NXTolerance
from classes.nx.nx_datums import NXDatum
from classes.nx.nx_datum_letter import NXDatumLetter

class NXImportElements():
    """ provide logic to import all elements to NX
    """

    def __init__(self, data) -> None:
        """ create new nx import elements object
        
            Parameters
            ----------
            data : SysMLData
                stores all sysml model information required to create 3d model

            Returns
            -------
        """
        self._data = data
        self._session = NXOpen.Session.GetSession()
        self._work_part = self._session.Parts.Work
        self._datum_letter = NXDatumLetter(initial_position=NXOpen.Point3d(-70.0, -70.0, 0.0))

        # assign project_id and commit_id to user attributes, to be available for later export
        self._work_part.SetUserAttribute("project_id", -1, str(self._data.project_id), NXOpen.Update.Option.Now)
        self._work_part.SetUserAttribute("commit_id", -1, str(self._data.commit_id), NXOpen.Update.Option.Now)

    def import_coordinate_frames(self):
        """ create coordinate frames of component and all geometric features
        
            Parameters
            ----------

            Returns
            -------
        """
        nx_coord = NXCoordFrame(session=self._session, work_part=self._work_part)

        # create coordinate frame of component
        c_df = self._data.component.c_datum_frame

        nx_c_df = nx_coord.create_coordinate_frame(trans=c_df.get_translation(), 
                                                   rot=c_df.get_rotation(),
                                                   datum=None, 
                                                   name=self._data.component.name)
        c_df.nx_cs = nx_c_df

        # create coordinate frame of geometric features
        for gf in self._data.component.get_geometric_features():
            logging.info("gf.name: %s", gf.name)
            
            gf_df = gf.gf_datum_frame

            logging.info("translation vector: %s", gf_df.get_translation())
            logging.info("rotation matrix: %s", gf_df.get_rotation())

            nx_gf_df = nx_coord.create_coordinate_frame(trans=gf_df.get_translation(), 
                                                   rot=gf_df.get_rotation(),
                                                   datum=c_df.nx_cs, 
                                                   name=gf.name)
            gf_df.nx_cs = nx_gf_df

    def import_shapes(self):
        """ create all shapes as surfaces 
        
            Parameters
            ----------

            Returns
            -------
        """

        for gf in self._data.component.get_geometric_features():
            logging.info("gf.name: %s", gf.name)
            logging.info("gf.shape.shape: %s", gf.shape.shape)

            # each sketch and surface is seperate object, so i can reuse them if necessary
            if gf.shape.shape == 'Cylinder':
                sketch = NXSketch(work_part=self._work_part)
                sketch.create_sketch(name=gf.name, cs=gf.gf_datum_frame.nx_cs)
                sketch.sketch_circle(radius=gf.shape.radius)

                surface = NXSurfaces(work_part=self._work_part, sketch=sketch._sketch, name=gf.name)
                gf.shape.nx_shape = surface.extrude(cs=gf.gf_datum_frame.nx_cs, distance=gf.shape.height)

            elif gf.shape.shape == 'Circle':
                sketch = NXSketch(work_part=self._work_part)
                sketch.create_sketch(name=gf.name, cs=gf.gf_datum_frame.nx_cs)
                sketch.sketch_line(length=gf.shape.radius)
            
                surface = NXSurfaces(work_part=self._work_part, sketch=sketch._sketch, name=gf.name)
                gf.shape.nx_shape = surface.revolve(cs=gf.gf_datum_frame.nx_cs)

            if gf.shape.nx_shape == None:
                logging.error("no nx_shape for %s", gf.name)
            else:
                logging.info("nx_shape of %s is of type %s", gf.name, type(gf.shape.nx_shape))

    def import_tolerances(self):
        """ create all tolerances 
        
            Parameters
            ----------

            Returns
            -------
        """   
        for idx, gf in enumerate(self._data.component.get_geometric_features()):
            self.__import_tolerances(gf=gf, gf_idx=idx)

    def __import_tolerances(self, gf, gf_idx):
        """ all logic required to set up tolerances according to sysml model
        
            Parameters
            ----------
            gf : GeometricFeature
                geometric feature for which tolerances shall be added
            gf_idx : int
                index of geometric feature in list stored in component object

            Returns
            -------
        """
        logging.info("starting to import tolerances of geometric feature %s", gf.name)
        for idx, t in enumerate(gf.get_tolerances()):
            logging.info("\tfound tolerance %s", t.name)

            # most simple case of tolerance
            if (t.get_binding("target_geofeat") == t.get_binding("datum_geofeat") and
                t.get_binding("target") == "feat" and 
                t.get_binding("datum") == "feat"):
                tolerance = NXTolerance(work_part=self._work_part, 
                                    sysml_tolerance=t, 
                                    feature_shape=gf.shape.nx_shape.GetFaces()[0], 
                                    datum_letter=None)
                tol = tolerance.create_tolerance(shift=idx+gf_idx*5)
            
            else:
                target = gf.shape.nx_shape.GetFaces()[0] # case: target is feature
                
                # setting up derived features if necessary
                datum_letter = None

                if t.get_binding("target") == "deri":
                    logging.info("CASE 1")
                    if type(gf.shape.nx_derived_datum) == type(NXDatum):
                        logging.info("CASE 11: targeted datum feature already defined")
                    else:
                        logging.info("CASE 12: targeted datum feature not defined so far")
                        letter, position = self._datum_letter.use_letter()
                        datum = NXDatum(work_part=self._work_part, shape=gf.shape, letter=letter, position=position)
                        centerline = datum.create_datum_axis()
                        datum_symbol = datum.create_datum_symbol()
                        gf.shape.nx_derived_datum = datum
                    target = gf.shape.nx_derived_datum.centerline

                # datum feature is not same as toleranced feature, so we need to get the datum feature
                gf_datum = self._data.component.get_geometric_feature_by_id(t.get_binding("datum_geofeat"))
                if t.get_binding("datum") == "deri":
                    logging.info("CASE 2")
                    if type(gf_datum.shape.nx_derived_datum) == type(NXDatum):
                        logging.info("CASE 21: derived datum feature already defined")
                    else: 
                        logging.info("CASE 22: derived datum feature not defined so far")
                        letter, position = self._datum_letter.use_letter()
                        datum_gf = NXDatum(work_part=self._work_part, shape=gf_datum.shape, letter=letter, position=position)
                        datum_gf.create_datum_axis()
                        datum_gf.create_datum_symbol()
                        gf_datum.shape.nx_derived_datum = datum_gf
                    datum_letter = gf_datum.shape.nx_derived_datum.letter
                
                if t.get_binding("datum") == "feat" and gf_datum.id != gf.id:
                    logging.info("CASE 3")

                    if type(gf_datum.shape.nx_feature_datum) == type(NXDatum):
                        logging.info("CASE 31: feature datum feature already defined")
                    else:
                        logging.info("CASE 32: feature datum feature not defined so far")
                        letter, position = self._datum_letter.use_letter()
                        datum_gf = NXDatum(work_part=self._work_part, shape=gf_datum.shape, letter=letter, position=position)
                        datum_gf.create_datum_symbol_on_shape()
                        gf_datum.shape.nx_feature_datum = datum_gf
                    datum_letter = gf_datum.shape.nx_feature_datum.letter
                
                logging.info("datum letter: %s", datum_letter)

                tolerance = NXTolerance(work_part=self._work_part, 
                                        sysml_tolerance=t, 
                                        feature_shape=target, 
                                        datum_letter=datum_letter)
                tol = tolerance.create_tolerance(shift=idx+gf_idx*5)