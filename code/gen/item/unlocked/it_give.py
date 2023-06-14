
def it_give(num, give_bool):
    """Creates the it_start files"""

    lst = []
    lst.append("#gives item")
    
    if give_bool:
        lst.append("give @s air{itm:" + str(num) + "} 1")
    else:
        lst.append('summon item ~ ~ ~ {Item:{id:"minecraft:air",tag:{itm:' + str(num) + '}}}') 
 
    lst.append("\n\n#setup data")
    
    return lst
