
def it_give(num):
    """Creates the it_give files"""

    lst = []
    lst.append("#base setup")
    lst.append("tag @s add itm" + str(num))
    lst.append("function main:it_disp/" + str(num))

    lst.append("\n\n\n#other data setup")
  
    
    return lst
