
def it_give(num, give_bool, item_data):
    """Creates the it_start files"""

    lst = []
    lst.append("#gives item")
    
    if give_bool:
        if len(item_data["custom_texture"]) > 0:
            item_custom_num = item_data["custom_texture_num"]
            lst.append("give @s " + item_data["item_type"] + "{itm:" + str(num) + ",CustomModelData:" + item_custom_num + "} 1")
        else:
            lst.append("give @s " + item_data["item_type"] + "{itm:" + str(num) + "} 1")  
    else:
        if len(item_data["custom_texture"]) > 0:
            item_custom_num = item_data["custom_texture_num"]
            lst.append('summon item ~ ~ ~ {Item:{id:"minecraft:' + item_data["item_type"] + '",tag:{itm:' + str(num) + 'CustomModelData:' + item_custom_num + '}}}')
        else:
            lst.append('summon item ~ ~ ~ {Item:{id:"minecraft:' + item_data["item_type"] + '",tag:{itm:' + str(num) + '}}}')  
        
        lst.append('summon item ~ ~ ~ {Item:{id:"minecraft:' + item_data["item_type"] + '",tag:{itm:' + str(num) + '}}}') 
 
    lst.append("\n\n#setup data")
    
    return lst
