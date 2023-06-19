
from gen.item.create_item import *


def it_disp(num, item_data):
    """Creates the it_dispr files"""
    
    lst = []
    lst.append("#display item")
    lst.append("clear @s " + item_data["item_type"] + "{is_itm:1,itm:" + str(num) + "}")
    
    item = insert_item(item_data, num)
    lst.append("item replace entity @s hotbar." + str(num-1) + " with " +  item)


    lst.append("\n\n\n#other") 
    
    return lst
