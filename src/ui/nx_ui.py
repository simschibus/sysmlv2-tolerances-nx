import logging
import json

from classes.nx.nx_import_elements import NXImportElements
from classes.nx.sysml_data import SysMLData
from classes.nx.import_handler import ImportHandler

from functions.nx_functions import get_tolerance_by_name

#------------------------------------------------------------------------------
# These imports are needed for the following template code
#------------------------------------------------------------------------------
import NXOpen
import NXOpen.BlockStyler
import NXOpen.UF
import NXOpen.Annotations

#------------------------------------------------------------------------------
# Represents Block Styler application cls
#------------------------------------------------------------------------------
class NxUi:
    # static class members
    theSession = None
    theUI = None
    # ------------------------------------------------------------------------------
    # Bit Option for Property: SnapPointTypesEnabled
    # ------------------------------------------------------------------------------
    SnapPointTypesEnabled_UserDefined = 1 << 0
    SnapPointTypesEnabled_Inferred = 1 << 1
    SnapPointTypesEnabled_ScreenPosition = 1 << 2
    SnapPointTypesEnabled_EndPoint = 1 << 3
    SnapPointTypesEnabled_MidPoint = 1 << 4
    SnapPointTypesEnabled_ControlPoint = 1 << 5
    SnapPointTypesEnabled_Intersection = 1 << 6
    SnapPointTypesEnabled_ArcCenter = 1 << 7
    SnapPointTypesEnabled_QuadrantPoint = 1 << 8
    SnapPointTypesEnabled_ExistingPoint = 1 << 9
    SnapPointTypesEnabled_PointonCurve = 1 << 10
    SnapPointTypesEnabled_PointonSurface = 1 << 11
    SnapPointTypesEnabled_PointConstructor = 1 << 12
    SnapPointTypesEnabled_TwocurveIntersection = 1 << 13
    SnapPointTypesEnabled_TangentPoint = 1 << 14
    SnapPointTypesEnabled_Poles = 1 << 15
    SnapPointTypesEnabled_BoundedGridPoint = 1 << 16
    SnapPointTypesEnabled_FacetVertexPoint = 1 << 17
    SnapPointTypesEnabled_DefiningPoint = 1 << 18
    # ------------------------------------------------------------------------------
    # Bit Option for Property: SnapPointTypesOnByDefault
    # ------------------------------------------------------------------------------
    SnapPointTypesOnByDefault_EndPoint = 1 << 3
    SnapPointTypesOnByDefault_MidPoint = 1 << 4
    SnapPointTypesOnByDefault_ControlPoint = 1 << 5
    SnapPointTypesOnByDefault_Intersection = 1 << 6
    SnapPointTypesOnByDefault_ArcCenter = 1 << 7
    SnapPointTypesOnByDefault_QuadrantPoint = 1 << 8
    SnapPointTypesOnByDefault_ExistingPoint = 1 << 9
    SnapPointTypesOnByDefault_PointonCurve = 1 << 10
    SnapPointTypesOnByDefault_PointonSurface = 1 << 11
    SnapPointTypesOnByDefault_PointConstructor = 1 << 12
    SnapPointTypesOnByDefault_BoundedGridPoint = 1 << 16
    SnapPointTypesOnByDefault_FacetVertexPoint = 1 << 17
    
    #------------------------------------------------------------------------------
    # Constructor for NX Styler class
    #------------------------------------------------------------------------------
    def __init__(self, dir_path):
        try:
            dlx_path = dir_path + "\\ui\\nx_ui.dlx"

            self.theSession = NXOpen.Session.GetSession()
            self.theUI = NXOpen.UI.GetUI()
            self.theDlxFileName = dlx_path
            self.theDialog = self.theUI.CreateDialog(self.theDlxFileName)
            self.theDialog.AddApplyHandler(self.apply_cb)
            self.theDialog.AddOkHandler(self.ok_cb)
            self.theDialog.AddUpdateHandler(self.update_cb)
            self.theDialog.AddInitializeHandler(self.initialize_cb)
            self.theDialog.AddDialogShownHandler(self.dialogShown_cb)

            self.is_imported = False
            self.dir_path = dir_path
            self.data = SysMLData()
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            raise ex
        
    
    # ------------------------------- DIALOG LAUNCHING ---------------------------------
    # 
    #     Before invoking this application one needs to open any part/empty part in NX
    #     because of the behavior of the blocks.
    # 
    #     Make sure the dlx file is in one of the following locations:
    #         1.) From where NX session is launched
    #         2.) $UGII_USER_DIR/application
    #         3.) For released applications, using UGII_CUSTOM_DIRECTORY_FILE is highly
    #             recommended. This variable is set to a full directory path to a file 
    #             containing a list of root directories for all custom applications.
    #             e.g., UGII_CUSTOM_DIRECTORY_FILE=$UGII_BASE_DIR\ugii\menus\custom_dirs.dat
    #
    #     CAUTION !!!
    #     I 'cheated' a bit to simplify this process. path gets set automatically
    # 
    #     You can create the dialog using one of the following way:
    # 
    #     1. Journal Replay
    # 
    #         1) Replay this file through Tool->Journal->Play Menu.
    # 
    #     2. USER EXIT
    # 
    #         1) Create the Shared Library -- Refer "Block UI Styler programmer's guide"
    #         2) Invoke the Shared Library through File->Execute->NX Open menu.
    # 
    #------------------------------------------------------------------------------
    
    #------------------------------------------------------------------------------
    # This method launches the dialog to screen
    #------------------------------------------------------------------------------
    def Launch(self):
        dialogResponse = NXOpen.BlockStyler.BlockDialog.DialogResponse.Invalid
        try:
            dialogResponse = self.theDialog.Launch()
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            self.theUI.NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
        
        return dialogResponse
    
    #------------------------------------------------------------------------------
    # Method Name: Dispose
    #------------------------------------------------------------------------------
    def Dispose(self):
        if self.theDialog != None:
            self.theDialog.Dispose()
            self.theDialog = None
    
    #------------------------------------------------------------------------------
    # ---------------------Block UI Styler Callback Functions--------------------------
    #------------------------------------------------------------------------------
    
    #------------------------------------------------------------------------------
    # Callback Name: initialize_cb
    #------------------------------------------------------------------------------
    def initialize_cb(self):
        try:
            # custom attempt to place ktmfk logo in block ui
            self.logo = self.theDialog.TopBlock.FindBlock("logo")
            img_path = self.dir_path + "\\img\\ktmfk-logo.bmp"
            self.GetBlockProperties(self.logo.Name).SetString("Bitmap", str(img_path))

            self.description = self.theDialog.TopBlock.FindBlock("description")
            self.group_import = self.theDialog.TopBlock.FindBlock("group_import")
            self.file_chooser = self.theDialog.TopBlock.FindBlock("file_chooser")
            self.separator = self.theDialog.TopBlock.FindBlock("separator")
            self.btn_import = self.theDialog.TopBlock.FindBlock("btn_import")
            self.group_export = self.theDialog.TopBlock.FindBlock("group_export")
            self.lbl_export_description = self.theDialog.TopBlock.FindBlock("lbl_export_description")
            self.selection = self.theDialog.TopBlock.FindBlock("selection0")
            self.btn_export = self.theDialog.TopBlock.FindBlock("btn_export")
            self.group = self.theDialog.TopBlock.FindBlock("group")
            self.lbl_project_id_title = self.theDialog.TopBlock.FindBlock("lbl_project_id_title")
            self.lbl_project_id = self.theDialog.TopBlock.FindBlock("lbl_project_id")
            self.separator0 = self.theDialog.TopBlock.FindBlock("separator0")
            self.lbl_commit_id_title = self.theDialog.TopBlock.FindBlock("lbl_commit_id_title")
            self.lbl_commit_id = self.theDialog.TopBlock.FindBlock("lbl_commit_id")
            self.separator01 = self.theDialog.TopBlock.FindBlock("separator01")
            self.lbl_component_id_title = self.theDialog.TopBlock.FindBlock("lbl_component_id_title")
            self.lbl_component_id = self.theDialog.TopBlock.FindBlock("lbl_component_id")
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            self.theUI.NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
        
    
    #------------------------------------------------------------------------------
    # Callback Name: dialogShown_cb
    # This callback is executed just before the dialog launch. Thus any value set 
    # here will take precedence and dialog will be launched showing that value. 
    #------------------------------------------------------------------------------
    def dialogShown_cb(self):
        try:
            # ---- Enter your callback code here -----
            pass
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            self.theUI.NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
        
    
    #------------------------------------------------------------------------------
    # Callback Name: apply_cb
    #------------------------------------------------------------------------------
    def apply_cb(self):
        errorCode = 0
        try:
            # ---- Enter your callback code here -----
            pass
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            errorCode = 1
            self.theUI.NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
        
        return errorCode
    
    #------------------------------------------------------------------------------
    # Callback Name: update_cb
    #------------------------------------------------------------------------------
    def update_cb(self, block):
        try:
            if block == self.logo:
                # ---- Enter your code here -----
                pass
            elif block == self.description:
                # ---- Enter your code here -----
                pass
            elif block == self.file_chooser:
                # ---- Enter your code here -----
                pass
            elif block == self.separator:
                # ---- Enter your code here -----
                pass
            elif block == self.btn_import:
                # ---- Enter your code here -----
                if self.is_imported:
                    self.theUI.NXMessageBox.Show("Information", NXOpen.NXMessageBox.DialogType.Information, "Komponente bereits importiert")
                    return

                # checking wether file is chosen
                path = self.file_chooser.Path
                if not path:
                    self.theUI.NXMessageBox.Show("Keine Datei ausgewählt", NXOpen.NXMessageBox.DialogType.Error, "Bitte Datei für Import auswählen")
                else:
                    try:    # start import
                        im_handler = ImportHandler()
                        im_handler.open_file(path)
                        im_handler.assign_project_id(sysml_data=self.data)
                        im_handler.assign_commit_id(sysml_data=self.data)

                        im_handler.read_component(sysml_data=self.data)

                        self.GetBlockProperties(self.lbl_project_id.Name).SetString("Label", str(self.data.project_id))
                        self.GetBlockProperties(self.lbl_commit_id.Name).SetString("Label", str(self.data.commit_id))
                        self.GetBlockProperties(self.lbl_component_id.Name).SetString("Label", str(self.data.component.id))

                        # start creating nx elements

                        nx_ie = NXImportElements(data=self.data)

                        nx_ie.import_coordinate_frames()
                        nx_ie.import_shapes()
                        nx_ie.import_tolerances()

                        self.theSession.Parts.Work.ModelingViews.WorkView.Orient(NXOpen.View.Canned.Trimetric, NXOpen.View.ScaleAdjustment.Fit)

                        self.is_imported = True
                    except Exception as ex:
                        self.theUI.NXMessageBox.Show("Import fehlgeschlagen", NXOpen.NXMessageBox.DialogType.Error, str(ex))
                pass
            elif block == self.lbl_export_description:
                # ---- Enter your code here -----
                pass
            elif block == self.selection:
                # ---- Enter your code here -----
                pass
            elif block == self.btn_export:
                # ---- Enter your code here -----
                selected = self.selection.GetSelectedObjects()
                change_list = []

                # check for changes

                if len(selected) <= 0:
                    self.theUI.NXMessageBox.Show("Keine Toleranz ausgewählt", NXOpen.NXMessageBox.DialogType.Error, "Bitte mindestens eine Toleranz für Export in Systemmodell auswählen")
                else:
                    work_part = self.theSession.Parts.Work
                    for t in selected:
                        try:
                            pmi_frame_builder = work_part.Annotations.CreatePmiFeatureControlFrameBuilder(t)
        
                            feature_data_list = pmi_frame_builder.FeatureControlFrameDataList
                            
                            feature_data = feature_data_list.FindItem(0)
                            
                            tol = feature_data.ToleranceValue
                            logging.info("trying to read user attribute from NX object of type %s", type(t))
                            value_id = t.GetUserAttribute("value_id", NXOpen.NXObject.AttributeType.String, -1).StringValue
                            logging.info("i read: %s with type %s", value_id, type(value_id))
                            
                            #name = t.Name
                            #sysml_tol = get_tolerance_by_name(self.data.component.get_geometric_features(), name)
                            #value_id = sysml_tol.value_id

                            change_list.append({'value_id': value_id,
                                                'value': tol})
                        except Exception as ex:
                            self.theUI.NXMessageBox.Show("Export fehlgeschlagen", NXOpen.NXMessageBox.DialogType.Error, str(ex))   
                    
                    # export changes

                    if len(change_list) > 0:
                        if self.data.project_id == '':
                            try:
                                self.data.project_id = work_part.GetUserAttribute("project_id", NXOpen.NXObject.AttributeType.String, -1).StringValue
                            except Exception as ex:
                                self.theUI.NXMessageBox.Show("Lesen fehlgeschlagen", NXOpen.NXMessageBox.DialogType.Error, "Lesen von project_id fehlgeschlagen")
                        if self.data.commit_id == '':
                            try:
                                self.data.commit_id = work_part.GetUserAttribute("commit_id", NXOpen.NXObject.AttributeType.String, -1).StringValue
                            except Exception as ex:
                                self.theUI.NXMessageBox.Show("Lesen fehlgeschlagen", NXOpen.NXMessageBox.DialogType.Error, "Lesen von commit_id fehlgeschlagen")

                        export = {
                            "project_id": self.data.project_id,
                            "old_commit_id": self.data.commit_id,
                            "changes": change_list
                        }

                        export_dir = self.dir_path.removesuffix("src")
                        export_path = export_dir + "data\changes.json"

                        with open(export_path, 'w', encoding='utf-8') as f:
                            json.dump(export, f, ensure_ascii=False, indent=4)
                        success_msg = "Änderungen in Datei exportiert: " + str(export_path)
                        self.theUI.NXMessageBox.Show("Export erfolgreich", NXOpen.NXMessageBox.DialogType.Information, success_msg)   
                    else:
                        self.theUI.NXMessageBox.Show("Export fehlgeschlagen", NXOpen.NXMessageBox.DialogType.Error, "Keine Änderungen gefunden")


                pass
            elif block == self.lbl_project_id_title:
                # ---- Enter your code here -----
                pass
            elif block == self.lbl_project_id:
                # ---- Enter your code here -----
                pass
            elif block == self.separator0:
                # ---- Enter your code here -----
                pass
            elif block == self.lbl_commit_id_title:
                # ---- Enter your code here -----
                pass
            elif block == self.lbl_commit_id:
                # ---- Enter your code here -----
                pass
            elif block == self.separator01:
                # ---- Enter your code here -----
                pass
            elif block == self.lbl_component_id_title:
                # ---- Enter your code here -----
                pass
            elif block == self.lbl_component_id:
                # ---- Enter your code here -----
                pass
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            self.theUI.NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
        
        return 0
    
    #------------------------------------------------------------------------------
    # Callback Name: ok_cb
    #------------------------------------------------------------------------------
    def ok_cb(self):
        errorCode = 0
        try:
            # ---- Enter your callback code here -----
            errorCode = self.apply_cb()
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            errorCode = 1
            self.theUI.NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
        
        return errorCode
    
    
    #------------------------------------------------------------------------------
    # Function Name: GetBlockProperties
    # Returns the propertylist of the specified BlockID
    #------------------------------------------------------------------------------
    def GetBlockProperties(self, blockID):
        try:
            return self.theDialog.GetBlockProperties(blockID)
        except Exception as ex:
            # ---- Enter your exception handling code here -----
            self.theUI.NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
        
        return None