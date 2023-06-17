
import os
import shutil



def create_textures(data, destination_folder):

    item_data = data["item_list"]

    for item in item_data:
        if len(item["custom_texture"]) > 0:
            item_type = item["item_type"]
            item_num = item["custom_texture_num"] 

            if os.path.exists('textures\\' + item_type + '.png'):
                source_file = 'textures\\' + item_type + '.png'
            else:
                source_file = 'textures\\aa_empty.png'
            destination_file = destination_folder + "assets\\minecraft\\textures\\item\\" + item_type + item_num + ".png"

            #copy texture over
            shutil.copy(source_file, destination_file)      

        