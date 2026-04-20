import logging

import NXOpen
import NXOpen.Annotations

import functions.nx_functions as nx_fct

class NXDatum():
    """ provide logic to create new NX native datums
    """

    def __init__(self, work_part, shape, letter, position) -> None:
        """ create new nx datum object
            
            Parameters
            ----------
            work_part : NXOpen.Part
                part of the current NX session
            shape : GeometricShape
                shape information of datum object
            letter : str
                datum letter
            position : 
                spatial position of pmi

            Returns
            -------
        """
        self._work_part = work_part
        self._shape = shape
        self._letter = letter
        self._position = position
        self._centerline = None     # use for later tolerance generation
        self._datum_symbol = None   # use for later tolerance generation

    @property
    def centerline(self):
        return self._centerline
    
    @property
    def letter(self):
        return self._letter

    def create_datum_axis(self):
        """ create new datum axis for given shape

            Parameters
            ----------

            Returns
            -------
            NXOpen.Annotations.PmiCenterline3d
        """
        pmi_centerline_builder = self._work_part.Annotations.Centerlines.CreatePmiCenterline3dBuilder(NXOpen.Annotations.PmiCenterline3d.Null)
        
        face = self._shape.nx_shape.GetFaces()[0]
        
        point = NXOpen.Point3d(0.0, 0.0, 0.0)
        
        pmi_centerline_builder.Face.Add(face, self._work_part.ModelingViews.WorkView, point)
        pmi_centerline_builder.AssociatedObjects.Nxobjects.Add(face)

        centerline = pmi_centerline_builder.Commit()
        logging.info("centerline: %s", type(centerline))
        pmi_centerline_builder.Destroy()

        self._centerline = centerline
        return centerline

    def create_datum_symbol(self):
        """ create new datum symbol according to centerline
        
            Parameters
            ----------

            Returns
            -------
            NXOpen.Annotations.Datum
        """
        pmi_symbol_builder = self._work_part.Annotations.Datums.CreatePmiDatumFeatureSymbolBuilder(NXOpen.Annotations.Datum.Null)

        pmi_symbol_builder.Letter = str(self._letter)
        pmi_symbol_builder.Origin.SetInferRelativeToGeometry(True)
        pmi_symbol_builder.Origin.Plane.PlaneMethod = NXOpen.Annotations.PlaneBuilder.PlaneMethodType.ModelView
        pmi_symbol_builder.Origin.Anchor = NXOpen.Annotations.OriginBuilder.AlignmentPosition.MidCenter

        added1 = pmi_symbol_builder.AssociatedObjects.Nxobjects.Add(self._centerline)

        pmi_symbol_builder.Origin.SetAssociativeOrigin(nx_fct.create_associative_origin_data())

        pmi_symbol_builder.Origin.Origin.SetValue(NXOpen.TaggedObject.Null, NXOpen.View.Null, self._position)

        datum_symbol = pmi_symbol_builder.Commit()
        logging.info("datum_symbol: %s", type(datum_symbol))
        pmi_symbol_builder.Destroy()

        self._datum_symbol = datum_symbol
        return datum_symbol
    
    def create_datum_symbol_on_shape(self):
        """ create new datum symbol according to face
        
            Parameters
            ----------

            Returns
            -------
            NXOpen.Annotations.Datum
        """
        pmi_symbol_builder = self._work_part.Annotations.Datums.CreatePmiDatumFeatureSymbolBuilder(NXOpen.Annotations.Datum.Null)

        pmi_symbol_builder.Letter = str(self._letter)
        pmi_symbol_builder.Origin.SetInferRelativeToGeometry(True)
        pmi_symbol_builder.Origin.Plane.PlaneMethod = NXOpen.Annotations.PlaneBuilder.PlaneMethodType.ModelView
        pmi_symbol_builder.Origin.Anchor = NXOpen.Annotations.OriginBuilder.AlignmentPosition.MidCenter

        face = self._shape.nx_shape.GetFaces()[0]
        added1 = pmi_symbol_builder.AssociatedObjects.Nxobjects.Add(face)

        pmi_symbol_builder.Origin.SetAssociativeOrigin(nx_fct.create_associative_origin_data())

        pmi_symbol_builder.Origin.Origin.SetValue(NXOpen.TaggedObject.Null, NXOpen.View.Null, self._position)

        datum_symbol = pmi_symbol_builder.Commit()
        logging.info("datum_symbol: %s", type(datum_symbol))
        pmi_symbol_builder.Destroy()

        self._datum_symbol = datum_symbol
        return datum_symbol