
def it_dur(num):
    """Creates the it_dur files"""

    lst = []
    lst.append("#displaying item, if dropped / picked up")
    lst.append("execute if entity @s[tag=itm" + str(num) + "] unless data entity @s Inventory[" +  str(num-1) + "].tag.is_itm run function main:it_disp/" + str(num))

    lst.append("\n\n\n#general item code")
    lst.append("execute if entity @s[nbt={SelectedItem:{tag:{itm:" + str(num) + "}}}]")
  
    
    return lst
