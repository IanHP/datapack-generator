from gui.generating import *
from gui.end import *
from gui.gen.destroy import *

import os 
import shutil

def start_gen(WINDOW):
    """Creates a datapack, and has the correct scenes in place
    """

    #set to the end scene 1
    widget_list = generating_gui(WINDOW)

    #source and destination folder
    source_folder = "dp_template\\"
    destination_folder = "dp_copy\\"

    #copy datapack over
    if os.path.exists(destination_folder):
        shutil.rmtree(destination_folder)
    shutil.copytree(source_folder, destination_folder)

    #change name
    os.rename(destination_folder, "test_dp\\")



    #reset scene
    destroy(widget_list)
    
    #set to end scene 2
    end_gui(WINDOW)



