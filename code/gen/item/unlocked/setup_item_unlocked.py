
from gen.item.unlocked.it_dur import *
from gen.item.unlocked.it_give import *
from gen.item.unlocked.main import *

def setup_item_unlocked(data, pages):
    """Creates all of the pages necessary for unlocked items
    """
    
    item_num = int(data["item_num"])

    ##Setup Main
    pages["data\\main\\functions\\main.mcfunction"] = main(item_num, pages["data\\main\\functions\\main.mcfunction"])


    ##Setup it_give folder
    for item_ind in range(1,item_num+1):
        state_dir = f"data\\main\\functions\\it_give\\{item_ind}.mcfunction"
        item_type = data["item_list"][item_ind-1]["item_type"]
        give_bool = data["unlock_item_type"] == "Give Items"
        pages[state_dir] = it_give(item_ind, give_bool, item_type)
    
    ##Setup it_dur folder
    for item_ind in range(1,item_num+1):
        state_dir = f"data\\main\\functions\\it_dur\\{item_ind}.mcfunction"
        pages[state_dir] = it_dur(item_ind)


    return pages
   
