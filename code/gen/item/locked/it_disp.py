
def it_disp(num, item_data):
    """Creates the it_dispr files"""
    
    lst = []
    lst.append("#display item")
    lst.append("clear @s " + item_data["item_type"] + "{is_itm:1,itm:" + str(num) + "}")
    
    if len(item_data["custom_texture"]) > 0:
        item_custom_num = item_data["custom_texture_num"]
        lst.append("item replace entity @s hotbar." + str(num-1) + " with " + item_data["item_type"] + "{is_itm:1,itm:" + str(num) + ",CustomModelData:" + item_custom_num +"} 1")
    else:
        lst.append("item replace entity @s hotbar." + str(num-1) + " with " + item_data["item_type"] + "{is_itm:1,itm:" + str(num) + "} 1")


    lst.append("\n\n\n#other") 
    
    return lst
