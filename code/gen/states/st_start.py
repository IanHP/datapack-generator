
def st_start(num):
    """Creates the st_start files"""

    lst = []
    lst.append("#set score")
    lst.append(f"scoreboard players set State Main {num}") 
    lst.append("\n#state setup")
    
    return lst
