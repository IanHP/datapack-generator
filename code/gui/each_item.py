
import tkinter as tk
import tkinter.ttk as ttk

from gui.gen.destroy import *
from gui.gen.save_data import * 
from gui.gen.place_widgets import *

from gen.start import *


def determine_item(data):
    """Determines which items is being generated and if there are any items to generate
    """

    #setup the item list if it needs to be setup
    if "item_list" not in data.keys():
        data["item_list"] = []

    #determine which item
    item_num = len(data["item_list"]) + 1

    #determine if there are enough items already
    item_bool = item_num <= int(data["item_num"])

    return item_num, item_bool

def next_page(WINDOW, widget_list, data):

    #save all of the data
    this_item = save_data(widget_list, {})
    data["item_list"].append(this_item)
    #print(data["item_list"])

    #reset this page
    destroy(widget_list)

    #setup next page
    item_num, item_bool = determine_item(data)
    if item_bool:
        gui_each_item(WINDOW, data, item_num)
    else:
        start_gen(WINDOW, data)
    

var1 = {}

def gui_each_item(WINDOW, data, item_num):
    """Allows for setup of each item for the DP
    """

    #setup up main variables
    widget_list = [] #list of every widget. 1d = each row. 2d = each widget

    #title text
    end_text = ttk.Label(WINDOW, text="Item Generator Page",
                         font=("Helvetica","16"))
    widget_list.append([{"widget":end_text}])

    #which item
    end_text = ttk.Label(WINDOW, text=f"Generating Item {item_num}")
    widget_list.append([{"widget":end_text}])

    #item type
    name_label = ttk.Label(WINDOW, text=f"Item Type: ")
 
    name_input = ttk.Entry(WINDOW, textvariable = tk.StringVar(WINDOW))
    name_input.delete(0, tk.END)
    name_input.insert(0,"air")
    widget_list.append([{"widget":name_label},
                        {"widget":name_input,"name":"item_type"}])  
    
    #which state is it connected to
    if data["state_item"] == "Include Both" or data["state_item"] == "Include States":  
        name_label = ttk.Label(WINDOW, text=f"State linked: ")
    
        name_input = ttk.Entry(WINDOW, textvariable = tk.StringVar(WINDOW))
        name_input.delete(0, tk.END)
        name_input.insert(0,"0")
        widget_list.append([{"widget":name_label},
                            {"widget":name_input,"name":"state_link"}])  
    
    #resource pack
    check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    var1["test"] = check_var
    
    gr_button = ttk.Checkbutton(WINDOW, text="Custom Texture", #creates widget
                            variable=check_var) 
    widget_list.append([{"widget":gr_button,"name":"custom_texture"}]) 
    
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
   

