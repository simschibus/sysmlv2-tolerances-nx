import logging

import NXOpen
import NXOpen.Annotations

import functions.nx_functions as nx_fct

class NXTolerance():
    """ provide logic to create tolerance as nx pmi
    """

    def __init__(self, work_part, sysml_tolerance, feature_shape, datum_letter) -> None:
        """ create new nx tolerance object
        
            Parameters
            ----------
            work_part : NXOpen.Part
                part of the current NX session
            sysml_tolerance : Tolerance
                tolerance object as created from sysml database
            feature_shape : NXOpen.Face
                toleranced shape
            datum_letter : str
                selected datum letter

            Returns
            -------
        """
        self._work_part = work_part
        self._sysml_tolerance = sysml_tolerance
        self._feature_shape = feature_shape
        self._datum_letter = datum_letter
        self._placement_origin = NXOpen.Point3d(70.0, 70.0, 0.0)
        self._placement_offset = 10.0

    def create_tolerance(self, shift):
        """ creates a new pmi tolerance
            datum feature equals target feature
            no derived datums or targets 
        
            Parameters
            ----------
            shift : float
                specifies how much tolerance frame gets shifted in 3d view
            
            Returns
            -------
            NXOpen.Annotations.Fcf
        """
        logging.info("## current tolerance:")
        logging.info("\tname: %s", self._sysml_tolerance.name)
        logging.info("\tid: %s", self._sysml_tolerance.id)
        logging.info("\tkind: %s", self._sysml_tolerance.kind)
        logging.info("\tvalue: %s", self._sysml_tolerance.value)
        logging.info("\tvalue_id: %s", self._sysml_tolerance.value_id)
        logging.info("\tprefix %s", self._sysml_tolerance.prefix)
        logging.info("\tbinding:")
        logging.info("\t\ttarget_geofeat: %s", self._sysml_tolerance.get_binding("target_geofeat"))
        logging.info("\t\ttarget: %s", self._sysml_tolerance.get_binding("target"))
        logging.info("\t\tdatum_geofeat: %s", self._sysml_tolerance.get_binding("datum_geofeat"))
        logging.info("\t\tdatum: %s", self._sysml_tolerance.get_binding("datum"))
        logging.info("##")

        pmi_frame_builder = self._work_part.Annotations.CreatePmiFeatureControlFrameBuilder(NXOpen.Annotations.Fcf.Null)
        pmi_frame_builder.Origin.SetInferRelativeToGeometry(True)
        pmi_frame_builder.Characteristic = self.__get_tolerance(kind=self._sysml_tolerance.kind)
        pmi_frame_builder.Origin.Plane.PlaneMethod = NXOpen.Annotations.PlaneBuilder.PlaneMethodType.ModelView

        pmi_frame_builder.Origin.SetAssociativeOrigin(nx_fct.create_associative_origin_data())

        placement_point = NXOpen.Point3d(self._placement_origin.X,
                                         self._placement_origin.Y,
                                         self._placement_origin.Z + self._placement_offset * shift)
        pmi_frame_builder.Origin.Origin.SetValue(NXOpen.TaggedObject.Null, NXOpen.View.Null, placement_point)
        pmi_frame_builder.Origin.SetInferRelativeToGeometry(True)

        added = pmi_frame_builder.AssociatedObjects.Nxobjects.Add(self._feature_shape)

        feature_data_list = pmi_frame_builder.FeatureControlFrameDataList
        feature_data = feature_data_list.FindItem(0)
        feature_data.ToleranceValue = str(self._sysml_tolerance.value)
        
        if self._datum_letter != None:
            feature_data.PrimaryDatumReference.Letter = str(self._datum_letter)

        tol_object = pmi_frame_builder.Commit()
        tol_object.SetName(self._sysml_tolerance.name)
        logging.info("trying to create user attribute for NX object of type %s", type(tol_object))
        tol_object.SetUserAttribute("value_id", -1, str(self._sysml_tolerance.value_id), NXOpen.Update.Option.Now)
        pmi_frame_builder.Destroy()

        logging.info("tol_object: %s", type(tol_object))
        return tol_object

    def __get_tolerance(self, kind):
        """ returns correct nx fcf characteristic according to input
        
            Parameters
            ----------
            kind : str
                chosen tolerance type

            Returns
            -------
            NXOpen.Annotations.FeatureControlFrameBuilderFcfCharacteristicMemberType
        """
        if kind == "Straightness":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Straightness
        elif kind == "Flatness":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Flatness
        elif kind == "Circularity":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Circularity
        elif kind == "Cylindricity":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Cylindricity
        elif kind == "ProfileLine":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.ProfileOfALine
        elif kind == "ProfileSurface":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.ProfileOfASurface
        elif kind == "Angularity":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Angularity
        elif kind == "Perpendicularity":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Perpendicularity
        elif kind == "Parallelism":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Parallelism
        elif kind == "Position":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Position
        elif kind == "Concentricity":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Concentricity
        elif kind == "Symmetry":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.Symmetry
        elif kind == "CircularRunout":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.CircularRunout
        elif kind == "TotalRunout":
            return NXOpen.Annotations.FeatureControlFrameBuilder.FcfCharacteristic.TotalRunout
        else:
            logging.warning("unknown tolerance: %s", kind)