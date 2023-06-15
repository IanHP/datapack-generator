
def it_disp(num):
    """Creates the it_dispr files"""

    lst = []
    lst.append("#display item")
    lst.append("clear @s air{is_itm:1,itm:" + str(num) + "}")
    lst.append("item replace entity @s hotbar." + str(num-1) + " with air{is_itm:1,itm:" + str(num) + "} 1")


    lst.append("\n\n\n#other") 
    
    return lst
