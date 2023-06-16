
def st_start(num, data):
    """Creates the st_start files"""

    lst = []
    lst.append("#set score")
    lst.append(f"scoreboard players set State Main {num}") 
    
    lst.append("\n#state setup")
   
    if "item_list" in data.keys():
        item_list = data["item_list"]
        
        for item_index, item in enumerate(item_list):
            if int(item["state_link"]) == num and int(item["state_link"]) != 0:
                lst.append("function main:it_give/" + str(item_index+1))
               
    
    return lst
