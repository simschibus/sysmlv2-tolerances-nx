import logging

import NXOpen
import NXOpen.Features

import functions.nx_functions as nx_fct

class NXCoordFrame():
    """ handle native nx coordinate frame
    """

    def __init__(self, session, work_part) -> None:
        """ create new nx coord frame object

            Parameters
            ----------
            session : NXOpen.Session
                current NX session
            work_part : NXOpen.Part
                part of the current NX session

            Returns
            -------
        """
        self._session = session
        self._work_part = work_part

    def create_coordinate_frame(self, trans, rot, datum, name):
        """ creates a new coordinate frame in nx
            searches for standard datum frame if no datum is given
            
            Parameters
            ----------
            trans : list<double>
                translation vector
            rot : list<double>
                roation matrix (inline row sorted)
            datum : NXOpen.CartesianCoordinateSystem
                datum coordinate frame
            name : str
                name of new coordinate frame
                    
            Returns
            -------
            NXOpen.CartesianCoordinateSystem
        """
        if datum == None: 
            datum = self._work_part.Features.FindObject("DATUM_CSYS(0)")
            datum = datum.FindObject("CSYSTEM 1")

        logging.info("datum type: %s", type(datum))

        if len(rot) == 0:
            logging.info("rotation matrix is empty. setting to unit matrix")
            rot = [1,0,0, 0,1,0, 0,0,1]
        elif len(rot) != 9:
            logging.info("rotation matrix is not of correct length but %s. setting to zeros", len(rot))
            rot = [0,0,0, 0,0,0, 0,0,0]
    
        if len(trans) == 0:
            logging.info("translation vector is empty. setting to zeros")
            trans = [0,0,0]
        elif len(trans) != 3:
            logging.info("translation vector is not of correct length but %s. setting to zeros", len(trans))
            trans = [0,0,0]

        r_x = [rot[0],rot[3],rot[6],]
        r_y = [rot[1],rot[4],rot[7],]

        p2 = nx_fct.add_vectors(trans, r_x)
        p3 = nx_fct.add_vectors(trans, r_y)

        point_1 = nx_fct.create_point_from_list_and_cs(work_part=self._work_part, list=trans, cs=datum)
        point_2 = nx_fct.create_point_from_list_and_cs(work_part=self._work_part, list=p2, cs=datum)
        point_3 = nx_fct.create_point_from_list_and_cs(work_part=self._work_part, list=p3, cs=datum)

        xform = self._work_part.Xforms.CreateXform(point_1, point_2, point_3, NXOpen.SmartObject.UpdateOption.WithinModeling, 1.0)

        cs_created = self._work_part.CoordinateSystems.CreateCoordinateSystem(xform, NXOpen.SmartObject.UpdateOption.WithinModeling)
        datumCsysBuilder1 = self._work_part.Features.CreateDatumCsysBuilder(NXOpen.Features.Feature.Null)     
        datumCsysBuilder1.Csys = cs_created    
        nXObject1 = datumCsysBuilder1.Commit()
        nXObject1.SetName(name)
        datumCsysBuilder1.Destroy()

        logging.info("new coordinate system created")

        return cs_created