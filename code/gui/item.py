
import tkinter as tk
import tkinter.ttk as ttk

from gui.gen.place_widgets import *
from gui.gen.save_data import *
from gui.gen.destroy import *

from gen.start import *
from gui.each_item import *

def next_page(WINDOW, widget_list, data):

    #save all of the data
    data = save_data(widget_list, data)

    #reset this page
    destroy(widget_list)

    #setup next page
    item_num, item_bool = determine_item(data)
    gui_each_item(WINDOW, data, item_num)

    """if data["state_item"] == "Include Both":
        gui_state(WINDOW, data)
    else:
        start_gen(WINDOW, data)"""

def item_type_toggle(WINDOW, widget_list, data):

    #save all of the data
    data = save_data(widget_list, data)

    #reset this page
    destroy(widget_list)

    #recreate page
    gui_item(WINDOW, data)


var1 = {}

def gui_item(WINDOW, data):
    """Allows for setup of item stuff for the DP
    """
    widget_list = []

    rp_bool = len(data["resource_pack"]) > 0

    if "item_lock" not in data.keys():
        data["item_lock"] = 'Unlocked Items'


    #title at the top
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Item Generator Page",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])

    #item type label


    #item type
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-- Item Type --",
    )
    widget_list.append([{"widget":title}])  
    
    button_var = tk.StringVar(WINDOW, data["item_lock"])
    var1["test"] = button_var

    button1 = ttk.Radiobutton(text="Unlocked Items", variable = button_var, value = "Unlocked Items", command=lambda: item_type_toggle(WINDOW, widget_list, data))
    button2 = ttk.Radiobutton(text="Locked Items", variable = button_var, value = "Locked Items", command=lambda: item_type_toggle(WINDOW, widget_list, data))

    widget_list.append([{"widget":button1,"name":"item_lock","button_var":button_var},
                        {"widget":button2,"name":"item_lock","button_var":button_var}])
   
    #Unlocked type
    if data["item_lock"] == 'Unlocked Items':
        title = ttk.Label(
            WINDOW,
            anchor=tk.E,
            text="-- Unlocked Item Type --",
        )
        widget_list.append([{"widget":title,"columnspan":2}])  

        button_var = tk.StringVar(WINDOW, "Give Items")
        var1["test"] = button_var

        button1 = ttk.Radiobutton(text="Give Items", variable = button_var, value = "Give Items")
        button2 = ttk.Radiobutton(text="Summon Items", variable = button_var, value = "Summon Items")

        widget_list.append([{"widget":button1,"name":"unlock_item_type","button_var":button_var},
                            {"widget":button2,"name":"unlock_item_type","button_var":button_var}])       

    

    #number of states
    name_label = ttk.Label(WINDOW, anchor=tk.E, #creates text
                            text=f"Number of Items: ")
    
    name_input = ttk.Entry(WINDOW, textvariable = tk.StringVar(WINDOW))
    name_input.delete(0, tk.END)
    name_input.insert(0,"9")
    widget_list.append([{"widget":name_label},
                        {"widget":name_input,"name":"item_num"}])  
    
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
