
def it_give(num, give_bool, item_data):
    """Creates the it_start files"""

    lst = []
    lst.append("#gives item")
    
    if give_bool:
        lst.append("give @s " + item_data["item_type"] + "{itm:" + str(num) + "} 1")
    else:
        lst.append('summon item ~ ~ ~ {Item:{id:"minecraft:' + item_data["item_type"] + '",tag:{itm:' + str(num) + '}}}') 
 
    lst.append("\n\n#setup data")
    
    return lst
