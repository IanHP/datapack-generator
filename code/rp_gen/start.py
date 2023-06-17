
import os 
import shutil

from gen.make_file import *
from rp_gen.create_model import *
from rp_gen.create_textures import *

def start_rp_gen(data):
    """Creates a rp, and has the correct scenes in place
    """


    #source and destination folder
    source_folder = "rp_template\\"
    destination_folder = data['DP Name'] + "_rp\\"

    #delete folder if exist
    if os.path.exists(destination_folder):
        shutil.rmtree(destination_folder)

    #copy rp over
    if os.path.exists(destination_folder):
        shutil.rmtree(destination_folder)
    shutil.copytree(source_folder, destination_folder)

    #create the files
    pages = {}
    
    #Creates the model files
    data, pages = create_model(data, pages)

    #create texture files
    create_textures(data, destination_folder)


    #print the files
    for page_name, page in pages.items():
        full_page_name = destination_folder + page_name
        make_file(full_page_name, page)

    return data

