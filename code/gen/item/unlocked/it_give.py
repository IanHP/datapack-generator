
from gen.item.create_item import *

def it_give(num, give_bool, item_data):
    """Creates the it_start files"""

    lst = []
    lst.append("#gives item")
    
    if give_bool:
        item = insert_item(item_data, num)
        lst.append("summon item ~ ~ ~ " +  item)
    
    else:
        item = summon_item(item_data, num)
        lst.append("summon item ~ ~ ~ " +  item)

 
    lst.append("\n\n#setup data")
    
    return lst
