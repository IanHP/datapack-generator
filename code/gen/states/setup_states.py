
from gen.states.book import *
from gen.states.end import *
from gen.states.start import *
from gen.states.main import *
from gen.states.st_start import *
from gen.states.st_dur import *

def setup_states(data, pages):
    """Creates all of the pages necessary for states
    """
    
    state_num = int(data["state_num"])

    ##main folder
    #book
    pages["data\\main\\functions\\book.mcfunction"] = book()

    #end
    pages["data\\main\\functions\\end.mcfunction"] = end()
 
    #start
    pages["data\\main\\functions\\start.mcfunction"] = start()

    #main 
    pages["data\\main\\functions\\main.mcfunction"] = main(state_num, pages["data\\main\\functions\\main.mcfunction"])

    ##st_start folder
    for state_ind in range(1, state_num+1):
        state_dir = f"data\\main\\functions\\st_start\\{state_ind}.mcfunction"
        pages[state_dir] = st_start(state_ind, data)

    ##st_dur folder
    for state_ind in range(1, state_num+1):
        state_dir = f"data\\main\\functions\\st_dur\\{state_ind}.mcfunction"

        if state_ind != state_num:
            pages[state_dir] = st_dur(f"st_dur/{state_ind+1}")
        else:
            pages[state_dir] = st_dur("end")
    

    return pages

      
