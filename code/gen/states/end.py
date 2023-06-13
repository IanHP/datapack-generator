
def end():
    """Creates the end file"""

    lst = []
    lst.append("#reset scoreboard")
    lst.append("scoreboard players set State Main 0") 
    lst.append("\n#other ends")
    
    return lst
