from gui.generating import *
from gui.end import *
from gui.gen.destroy import *

import os 
import shutil

from gen.make_load import *
from gen.make_file import *
from gen.setup_states import *

def start_gen(WINDOW, data):
    """Creates a datapack, and has the correct scenes in place
    """

    #set to the end scene 1
    widget_list = generating_gui(WINDOW)

    #source and destination folder
    source_folder = "dp_template\\"
    destination_folder = data['DP Name'] + "_dp\\"

    #delete folder if exist
    if os.path.exists(destination_folder):
        shutil.rmtree(destination_folder)

    #copy datapack over
    if os.path.exists(destination_folder):
        shutil.rmtree(destination_folder)
    shutil.copytree(source_folder, destination_folder)

    #create the files
    pages = {}
    
    #create load
    pages = make_load(data, pages)

    #if state enabled, load in states
    if data["state_item"] == "Include Items" or data["state_item"] == "Include Both":
        pages = setup_states(data, pages)


    #print the files
    for page_name, page in pages.items():
        full_page_name = destination_folder + page_name
        make_file(full_page_name, page)

    #reset scene
    destroy(widget_list)
    
    #set to end scene 2
    end_gui(WINDOW)



