import logging

import NXOpen
import NXOpen.Features

class NXSurfaces():
    """ provide logic to create surfaces
    """

    def __init__(self, work_part, sketch, name) -> None:
        """ create new nx surface object
        
            Parameters
            ----------
            work_part : NXOpen.Part
                part of the current NX session
            sketch : NXOpen.Sketch
                sketch to be used to create surface
            name : str
                name of geometric feature defining surface

            Returns
            -------
        """
        self._work_part = work_part
        self._sketch = sketch
        self._name = name

    def extrude(self, cs, distance):
        """ create extrusion
        
            Parameters
            ----------
            cs : NXOpen.CartesianCoordinateSystem
                datum coordinate frame to align extrusion
            distance : double
                height of extrusion
            
            Returns
            -------
            NXOpen.Features.Extrude
        """
        ext_builder = self._work_part.Features.CreateExtrudeBuilder(NXOpen.Features.Feature.Null)
        ext_builder.AllowSelfIntersectingSection(True)
        ext_builder.BooleanOperation.Type = NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Create
        ext_builder.BooleanOperation.SetTargetBodies([NXOpen.Body.Null])
        ext_builder.Limits.StartExtend.Value.SetFormula("0")
        ext_builder.Limits.EndExtend.Value.SetFormula(str(distance))
        ext_builder.FeatureOptions.BodyType = NXOpen.GeometricUtilities.FeatureOptions.BodyStyle.Sheet

        section = self._work_part.Sections.CreateSection(0.0095, 0.01, 0.5)
        section.SetAllowedEntityTypes(NXOpen.Section.AllowTypes.OnlyCurves)

        ext_builder.Section = section

        selection_rule = self._work_part.ScRuleFactory.CreateRuleOptions()
        selection_rule.SetSelectedFromInactive(False)

        features = [NXOpen.Features.Feature.Null]
        features[0] = self._sketch.Feature

        curve_rule = self._work_part.ScRuleFactory.CreateRuleCurveFeature(features, NXOpen.DisplayableObject.Null, selection_rule)

        selection_rule.Dispose()

        rules = [curve_rule]
        helpPoint = NXOpen.Point3d(0.0, 0.0, 0.0)
        section.AddToSection(rules, NXOpen.NXObject.Null, NXOpen.NXObject.Null, NXOpen.NXObject.Null, helpPoint, NXOpen.Section.Mode.Create, False)

        origin = cs.Origin      # NXOpen.Point3d
        csMatrix = cs.Orientation.Element
        axisZ = NXOpen.Point3d(origin.X + csMatrix.Zx, origin.Y + csMatrix.Zy, origin.Z + csMatrix.Zz) 

        p_origin = self._work_part.Points.CreatePoint(origin)   # NXOpen.Point
        p_axisZ = self._work_part.Points.CreatePoint(axisZ)     # NXOpen.Point
        
        ext_builder.Direction = self._work_part.Directions.CreateDirection(p_origin, p_axisZ, NXOpen.SmartObject.UpdateOption.WithinModeling)

        ext_feature = ext_builder.CommitFeature()
        logging.info("ext_feature: %s", type(ext_feature))
        ext_feature.SetName(self._name)
        ext_builder.Destroy()

        return ext_feature
    
    def revolve(self, cs):
        """ create revolution 
        
            Parameters
            ----------
            cs : NXOpen.CartesianCoordinateSystem
                datum coordinate frame to align revolution

            Returns
            -------
            NXOpen.Features.Revolve
        """
        rev_builder = self._work_part.Features.CreateRevolveBuilder(NXOpen.Features.Feature.Null)
        rev_builder.Limits.StartExtend.Value.SetFormula("0")
        rev_builder.Limits.EndExtend.Value.SetFormula("360")
        rev_builder.BooleanOperation.Type = NXOpen.GeometricUtilities.BooleanOperation.BooleanType.Create
        rev_builder.FeatureOptions.BodyType = NXOpen.GeometricUtilities.FeatureOptions.BodyStyle.Sheet

        section = self._work_part.Sections.CreateSection(0.0095, 0.01, 0.5)
        section.SetAllowedEntityTypes(NXOpen.Section.AllowTypes.OnlyCurves)

        rev_builder.Section = section

        selection_rule = self._work_part.ScRuleFactory.CreateRuleOptions()
        selection_rule.SetSelectedFromInactive(False)

        features = [NXOpen.Features.Feature.Null]
        features[0] = self._sketch.Feature

        curve_rule = self._work_part.ScRuleFactory.CreateRuleCurveFeature(features, NXOpen.DisplayableObject.Null, selection_rule)

        selection_rule.Dispose()

        rules = [curve_rule]
        helpPoint = NXOpen.Point3d(0.0, 0.0, 0.0)
        section.AddToSection(rules, NXOpen.NXObject.Null, NXOpen.NXObject.Null, NXOpen.NXObject.Null, helpPoint, NXOpen.Section.Mode.Create, False)

        origin = cs.Origin
        csMatrix = cs.Orientation.Element
        axisZ = NXOpen.Point3d(origin.X + csMatrix.Zx, origin.Y + csMatrix.Zy, origin.Z + csMatrix.Zz) 
        
        logging.info("origin = [%d, %d, %d]", origin.X, origin.Y, origin.Z)
        logging.info("axisZ = [%d, %d, %d]", axisZ.X, axisZ.Y, axisZ.Z)

        p_origin = self._work_part.Points.CreatePoint(origin)   # NXOpen.Point
        p_axisZ = self._work_part.Points.CreatePoint(axisZ)     # NXOpen.Point
        
        direction = self._work_part.Directions.CreateDirection(p_origin, p_axisZ, NXOpen.SmartObject.UpdateOption.WithinModeling)
        
        rev_builder.Axis = self._work_part.Axes.CreateAxis(p_origin, direction, NXOpen.SmartObject.UpdateOption.WithinModeling)

        rev_feature = rev_builder.CommitFeature()
        logging.info("rev_feature: %s", type(rev_feature))
        rev_feature.SetName(self._name)
        rev_builder.Destroy()

        return rev_feature