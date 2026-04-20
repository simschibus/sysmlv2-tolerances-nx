import logging

import NXOpen

from classes.models.tolerance import Tolerance

def create_point_from_list(work_part, list):
    """ create new point from given list
    
        Parameters
        ----------
        work_part : NXOpen.Part
            part of the current NX session
        list : list
            contains coordinates [x, y, z]
        
        Returns
        -------
        NXOpen.Point
    """        
    return work_part.Points.CreatePoint(NXOpen.Point3d(float(list[0]), float(list[1]), float(list[2])))

def create_point_from_list_and_cs(work_part, list, cs):
    """ create new point based on coordinate frame and vector
    
        Parameters
        ----------
        work_part : NXOpen.Part
            part of the current NX session
        list : list
            contains coordinates [x, y, z]
        cs : NXOpen.CartesianCoordinateSystem
            coordinate system serving as datum
            
        Returns
        -------
        NXOpen.Point
    """          
    x = work_part.Scalars.CreateScalar(float(list[0]), NXOpen.Scalar.DimensionalityType.Length, NXOpen.SmartObject.UpdateOption.WithinModeling)
    y = work_part.Scalars.CreateScalar(float(list[1]), NXOpen.Scalar.DimensionalityType.Length, NXOpen.SmartObject.UpdateOption.WithinModeling)
    z = work_part.Scalars.CreateScalar(float(list[2]), NXOpen.Scalar.DimensionalityType.Length, NXOpen.SmartObject.UpdateOption.WithinModeling)
            
    return work_part.Points.CreatePoint(cs, x, y, z, NXOpen.SmartObject.UpdateOption.WithinModeling)

def add_vectors(vec_a, vec_b):
    """ simple method to add to vectors stored in lists
    
        Parameters
        ----------
        vec_a : list<double>
            first vector
        vec_b : list<double>
            second vector

        Returns
        -------
        list<double>
    """
    if len(vec_a) != len(vec_b):
        logging.warning("length not matching")
        return
    r = []
    for i in range (0,len(vec_a)):
        r.append(vec_a[i] + vec_b[i])
    return r

def create_associative_origin_data():
        """ creates new associative origin data
        
        Parameters
        ----------

        Returns
        -------
        NXOpen.Annotations.AnnotationAssociativeOriginData_Struct
        """
        assoc_origin = NXOpen.Annotations.Annotation.AssociativeOriginData()
        
        assoc_origin.OriginType = NXOpen.Annotations.AssociativeOriginType.Drag
        assoc_origin.View = NXOpen.View.Null
        assoc_origin.ViewOfGeometry = NXOpen.View.Null
        assoc_origin.PointOnGeometry = NXOpen.Point.Null
        assoc_origin.VertAnnotation = NXOpen.Annotations.Annotation.Null
        assoc_origin.VertAlignmentPosition = NXOpen.Annotations.AlignmentPosition.TopLeft
        assoc_origin.HorizAnnotation = NXOpen.Annotations.Annotation.Null
        assoc_origin.HorizAlignmentPosition = NXOpen.Annotations.AlignmentPosition.TopLeft
        assoc_origin.AlignedAnnotation = NXOpen.Annotations.Annotation.Null
        assoc_origin.DimensionLine = 0
        assoc_origin.AssociatedView = NXOpen.View.Null
        assoc_origin.AssociatedPoint = NXOpen.Point.Null
        assoc_origin.OffsetAnnotation = NXOpen.Annotations.Annotation.Null
        assoc_origin.OffsetAlignmentPosition = NXOpen.Annotations.AlignmentPosition.TopLeft
        assoc_origin.XOffsetFactor = 0.0
        assoc_origin.YOffsetFactor = 0.0
        assoc_origin.StackAlignmentPosition = NXOpen.Annotations.StackAlignmentPosition.Above

        logging.info("assoc_origin: %s", type(assoc_origin))

        return assoc_origin

def get_tolerance_by_name(geometric_features, name):
    """ search within all geometric features for tolerance matching given name

        Parameters
        ----------
        geometric_features : list <GeometricFeature>
            list of all geometric features in workspace
        name : str
            name of searched tolerance

        Returns
        -------
        Tolerance
    """
    for gf in geometric_features:
         t = gf.get_tolerance_by_name(name)
         logging.info("search in gf '%s' found type '%s'", gf.name, type(t))
         logging.info("reference type: %s", type(Tolerance))
         if isinstance(t, Tolerance):
              logging.info("entered if statement")
              return t
    logging.warning(f"Tolerance '{name}' not found in given list of geometric features")
