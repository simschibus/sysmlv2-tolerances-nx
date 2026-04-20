import os
import logging
from datetime import datetime

import NXOpen
import NXOpen.UF

from ui.nx_ui import NxUi

from classes.nx.sysml_data import SysMLData
from classes.nx.import_handler import ImportHandler
from classes.nx.nx_coord_frame import NXCoordFrame
from classes.nx.nx_import_elements import NXImportElements
from classes.nx.nx_sketches import NXSketch
from classes.nx.nx_surfaces import NXSurfaces

def main():
    """ start to script
        configuration
        setting up ui
    """
    listing_window, dir_path = config()

    ui_block = None
    try:
        ui_block =  NxUi(dir_path=dir_path)
        #  The following method shows the dialog immediately
        ui_block.Launch()
    except Exception as ex:
        # ---- Enter your exception handling code here -----
        NXOpen.UI.GetUI().NXMessageBox.Show("Block Styler", NXOpen.NXMessageBox.DialogType.Error, str(ex))
    finally:
        if ui_block != None:
            ui_block.Dispose()
            ui_block = None

    logging.info(f"---###--- Script terminated\t\t\t\t\t\t---###---")
    return

def config(show_listing_start_up=False):
    """ configuration method
        setting up log file
        setting up nx information panel (deprecated in this client)

        Parameters
        ----------
        show_listing_start_up : bool = False
            wether to print header to nx information panel or not
    
        Returns
        -------
        NXOpen.ListingWindow
        str 
    """
    dir_path = os.path.dirname(os.path.realpath(__file__))

    now = datetime.now()
    time_file_name = now.strftime("%Y%m%d-%H%M%S")

    log_dir = dir_path.removesuffix("src")

    log_file_name = f'{log_dir}data\\log\\{time_file_name}-nxclient.log'
    logging.basicConfig(filename=log_file_name, encoding='utf-8', level=logging.INFO)

    date_time = now.strftime("%d.%m.%Y, %H:%M:%S")
    logging.info(f"---###--- \t\t\t\t\t\t\t\t\t\t---###---")
    logging.info(f"###---### Script started at {date_time}\t###---###")
    logging.info(f"---###--- \t\t\t\t\t\t\t\t\t\t---###---")

    listing_window = NXOpen.Session.GetSession().ListingWindow
    listing_window.CloseWindow() #close to reset window to empty

    if show_listing_start_up:
        print_header_smart(listing_window=listing_window)

    return listing_window, dir_path

def print_header_smart(listing_window):
    """ print ascii ktmfk logo to listing window
    
        Parameters
        ----------
        listing_window : NXOpen.ListingWindow

        Returns
        -------
    """
    listing_window.Open()
    with open('Z:/Siemens NX/NXClient/src/ktmfk-logo.txt', 'r') as f:
        for line in f:
            listing_window.WriteFullline(line.rstrip())
        listing_window.WriteFullline("")
    f.close()
    listing_window.Close()
    return

def print_to_listing_window(listing_window, text):
    """ small helper to print line to listing window
    
        Parameters
        ----------
        listing_window : NXOpen.ListingWindow

        text : str
            text to be displayed

        Returns
        -------
    """
    listing_window.Open()
    listing_window.WriteFullline(text)
    listing_window.Close()
    return

if __name__ == '__main__':
    main()
