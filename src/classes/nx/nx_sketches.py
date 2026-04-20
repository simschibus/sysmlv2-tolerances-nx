import logging
import math

import NXOpen
import NXOpen.Features
import NXOpen.GeometricUtilities
import NXOpen.Preferences

class NXSketch():
    """ provide logic to create simple sketches based on sysml model
    """

    def __init__(self, work_part) -> None:
        """ create new nx sketch object
        
            Parameters
            ----------
            work_part : NXOpen.Part
                part of the current NX session

            Returns
            -------
        """
        self._work_part = work_part
        self._name = ''
        self._sketch = None

    
    def create_sketch(self, name, cs):
        """ creates a new sketch according to coordinate system
            
            Parameters
            ----------
            name : str
                name of geometric feature defining sketch
            cs : NXOpen.CartesianCoordinateSystem
                origin of sketch
            
            Returns
            -------
        """
        self._name = name

        origin = cs.Origin
        csMatrix = cs.Orientation.Element
        sketchPlane = self._work_part.Datums.CreateFixedDatumPlane(origin, csMatrix)
        axisX = NXOpen.Point3d(origin.X + csMatrix.Xx, origin.Y + csMatrix.Xy, origin.Z + csMatrix.Xz) 
        horizAxis = self._work_part.Datums.CreateFixedDatumAxis(origin, axisX)

        sketchPlane.Feature.SetName(name)
        horizAxis.Feature.SetName(name)

        logging.info("origin: %s", type(origin))
        logging.info("origin = [%d, %d, %d]", origin.X, origin.Y, origin.Z)
        logging.info("axisX: %s", type(axisX))
        logging.info("axisX = [%d, %d, %d]", axisX.X, axisX.Y, axisX.Z)
        logging.info("csMatrix: %s", type(csMatrix))
        logging.info("[%d, %d, %d]", csMatrix.Xx, csMatrix.Yx, csMatrix.Zx)
        logging.info("[%d, %d, %d]", csMatrix.Xy, csMatrix.Yy, csMatrix.Zy)
        logging.info("[%d, %d, %d]", csMatrix.Xz, csMatrix.Yz, csMatrix.Zz)
        logging.info("sketchPlane: %s", sketchPlane)

        sketchBuilder = self._work_part.Sketches.CreateNewSketchInPlaceBuilder(NXOpen.Sketch.Null)
        sketchBuilder.PlaneOrFace.Value = sketchPlane
        sketchBuilder.Axis.Value = horizAxis
        sketchBuilder.SketchOrigin = self._work_part.Points.CreatePoint(origin)

        sketchBuilder.PlaneOption = NXOpen.Sketch.PlaneOption.Inferred

        self._sketch = sketchBuilder.Commit()
        self._sketch.SetName(name)

        sketchPlane.Feature.HideBody()
        horizAxis.Feature.HideBody()
        sketchBuilder.Destroy()

        logging.info("_sketch: %s", type(self._sketch))

        return
    
    def __activate_sketch(self):
        """ activate sketch for editing

            Parameters
            ----------

            Returns
            -------
        """
        self._sketch.Activate(NXOpen.Sketch.ViewReorient.FalseValue)

    def __update_and_deactivate_sketch(self):
        """ update sketch and deactivate sketch. necessary to be able to continue working
        
            Parameters
            ----------

            Returns
            -------
        """
        self._sketch.Deactivate(NXOpen.Sketch.ViewReorient.FalseValue, NXOpen.Sketch.UpdateLevel.Model)
        self._sketch.Feature.HideBody()

    def sketch_circle(self, radius):
        """ sketch new circle with given radius around origin of sketch
        
            Parameters
            ----------
            radius : double
                radius of circle
            
            Returns
            -------
        """
        self.__activate_sketch()
        
        orientation = self._sketch.Orientation  # NXMatrix
        center = self._sketch.Origin            # NXPoint3d

        logging.info("orientation: %s", type(orientation))
        logging.info("[%d, %d, %d]", orientation.Element.Xx, orientation.Element.Yx, orientation.Element.Zx)
        logging.info("[%d, %d, %d]", orientation.Element.Xy, orientation.Element.Yy, orientation.Element.Zy)
        logging.info("[%d, %d, %d]", orientation.Element.Xz, orientation.Element.Yz, orientation.Element.Zz)
        logging.info("center: %s", type(center))
        logging.info("center = [%d, %d, %d]", center.X, center.Y, center.Z)

        circle = self._work_part.Curves.CreateArc(center, orientation, float(radius), 0.0, ( 360.0 * math.pi/180.0 ))
        self._sketch.AddGeometry(circle, NXOpen.Sketch.InferConstraintsOption.InferNoConstraints)

        logging.info("circle: %s", type(circle))

        self.__update_and_deactivate_sketch()
        return

    def sketch_line(self, length):
        """ sketch new line with given length starting at origin. goes along positive x axis
        
            Parameters
            ----------
            length : double
                length of line

            Returns
            -------
        """
        self.__activate_sketch()

        center = self._sketch.Origin                    # NXPoint3d
        axisX = NXOpen.Point3d(center.X + float(length), center.Y, center.Z) 

        line = self._work_part.Curves.CreateLine(center, axisX)
        self._sketch.AddGeometry(line, NXOpen.Sketch.InferConstraintsOption.InferNoConstraints)

        self.__update_and_deactivate_sketch()
        return