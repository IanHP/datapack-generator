
import tkinter as tk
import tkinter.ttk as ttk

from gui.gen.place_widgets import *
from gui.gen.save_data import *
from gui.gen.destroy import *

from gui.state import *
from gen.start import *

def next_page(WINDOW, widget_list, data):

    #save all of the data
    data = save_data(widget_list, data)

    #reset this page
    destroy(widget_list)

   #setup next page
    if data["state_item"] == "Include Both":
        gui_state(WINDOW, data)
    else:
        start_gen(WINDOW, data)



def gui_item(WINDOW, data):
    """Allows for setup of item stuff for the DP
    """

    widget_list = []

    #title at the top
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Item Generator Page",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])

    #label
    label = ttk.Label(WINDOW, anchor=tk.E, text="Not yet setup")
    widget_list.append([{"widget":label}])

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
