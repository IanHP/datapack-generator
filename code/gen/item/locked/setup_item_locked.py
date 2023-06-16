from gen.item.locked.main import *
from gen.item.locked.it_disp import *
from gen.item.locked.it_dur import *
from gen.item.locked.it_give import *


def setup_item_locked(data, pages):
    """Creates all of the pages necessary for locked items
    """
    
    item_num = int(data["item_num"])

    ##Setup Main
    pages["data\\main\\functions\\main.mcfunction"] = main(item_num, pages["data\\main\\functions\\main.mcfunction"])


    #setup it_disp
    for item_ind in range(1, item_num+1):
        item_dir = f"data\\main\\functions\\it_disp\\{item_ind}.mcfunction"
        item_type = data["item_list"][item_ind-1]["item_type"]
        pages[item_dir] = it_disp(item_ind, item_type)  


    #setup it_dur
    for item_ind in range(1, item_num+1):
        item_dir = f"data\\main\\functions\\it_dur\\{item_ind}.mcfunction"
        pages[item_dir] = it_dur(item_ind)  

    #setup it_give
    for item_ind in range(1, item_num+1):
        item_dir = f"data\\main\\functions\\it_give\\{item_ind}.mcfunction"
        pages[item_dir] = it_give(item_ind) 

    return pages