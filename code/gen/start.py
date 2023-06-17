from gui.generating import *
from gui.end import *
from gui.gen.destroy import *

import os 
import shutil

from gen.make_load import *
from gen.make_file import *
from gen.make_main import *
from gen.states.setup_states import *
from gen.item.unlocked.setup_item_unlocked import *
from gen.item.locked.setup_item_locked import *
from rp_gen.start import *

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

    #create RP
    data = start_rp_gen(data)

    ##THE MAIN FILES
    pages = make_load(data, pages)
    pages = make_main(data, pages)

    ##OTHER FILES
    #if state enabled, load in states
    if data["state_item"] == "Include States" or data["state_item"] == "Include Both":
        pages = setup_states(data, pages)

    #if item enabled, load in states
    if (data["state_item"] == "Include Items" or data["state_item"] == "Include Both") and data["item_lock"] == 'Unlocked Items':
        pages = setup_item_unlocked(data, pages)

    if (data["state_item"] == "Include Items" or data["state_item"] == "Include Both") and data["item_lock"] == 'Locked Items':
        pages = setup_item_locked(data, pages)


    #print the files
    for page_name, page in pages.items():
        full_page_name = destination_folder + page_name
        make_file(full_page_name, page)

    #reset scene
    destroy(widget_list)
    
    #set to end scene 2
    end_gui(WINDOW)



