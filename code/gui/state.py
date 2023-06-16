
import tkinter as tk
import tkinter.ttk as ttk

from gui.gen.place_widgets import *
from gui.gen.save_data import *
from gui.gen.destroy import *

from gui.item import *
from gen.start import *

def next_page(WINDOW, widget_list, data):

    #save all of the data
    data = save_data(widget_list, data)

    #reset this page
    destroy(widget_list)

    #Generate the datapack (SHOULD BE IN LAST)
    if data["state_item"] == "Include Both":
        gui_item(WINDOW, data)
    else:
        start_gen(WINDOW, data)






def gui_state(WINDOW, data):
    """Allows for setup of item stuff for the DP
    """

    widget_list = []

    #title at the top
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="State Generator Page",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])

    #number of states
    name_label = ttk.Label(WINDOW, anchor=tk.E, #creates text
                            text=f"Number of States: ")
    
    name_input = ttk.Entry(WINDOW, textvariable = tk.StringVar(WINDOW))
    name_input.delete(0, tk.END)
    name_input.insert(0,"15")
    widget_list.append([{"widget":name_label},
                        {"widget":name_input,"name":"state_num"}])  

    #arrows
    back_button = ttk.Button(
        WINDOW,
        text="Exit",
        command=WINDOW.destroy
    )
    front_button = ttk.Button(
        WINDOW,
        text="-->",
        command=lambda: next_page(WINDOW, widget_list, data)
    )
    widget_list.append([{"widget":back_button}, 
                        {"widget":front_button}])

    #place everything
    place_widgets(WINDOW, widget_list)
