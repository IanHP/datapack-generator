
def st_dur(num):
    """Creates the st_dur files"""

    lst = []
    lst.append("#during")
    lst.append("\n\n#Detect end") 
    lst.append(f"execute if [cond] run function main:{num}")
    
    return lst
