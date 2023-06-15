
def it_dur(num):
    """Creates the it_dur files"""

    lst = []
    lst.append("#code that runs as you hold")
    lst.append("execute as @a[nbt={SelectedItem:{tag:{itm:" + str(num) + "}}}] at @s")

    lst.append("\n\n\n#code that runs after hold") 
    
    return lst
