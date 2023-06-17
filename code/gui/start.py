import tkinter as tk
import tkinter.ttk as ttk
import numpy as np

from gui.gen.place_widgets import *
from gui.gen.destroy import *
from gui.gen.save_data import *

from gen.start import *
from gui.item import *
from gui.state import *


## LIST OF FUNCTIONS USED IN THIS GUI ##
def next_page(WINDOW, widget_list, data):

    #save all of the data
    data = save_data(widget_list, data)

    #reset this page
    destroy(widget_list)

    #setup next page
    if data["state_item"] == "Include States" or data["state_item"] == "Include Both":
        gui_state(WINDOW, data)
    elif data["state_item"] == "Include Items":
        gui_item(WINDOW, data)
    else:
        start_gen(WINDOW, data)



## LIST OF FUNCTIONS USED IN THIS GUI ##




## THE DISPLAY OF THE GUI ##
#here so that the IntVars load correctly :/
var1 = {}

def gui_start(WINDOW, data):
    """The initial GUI for creating the datapack
    """
    #setup up main variables
    widget_list = [] #list of every widget. 1d = each row. 2d = each widget
    
    #title at the top
    title = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="Main Commission Generator Page",
        font=("Helvetica","16","bold")
    )
    widget_list.append([{"widget":title,"columnspan":5}])

    #name of datapack
    name_label = ttk.Label(WINDOW, anchor=tk.E, #creates text
                text=f"DP Name (no _dp): ")
    
    name_input = ttk.Entry(WINDOW, textvariable = tk.StringVar(WINDOW))
    name_input.delete(0, tk.END)
    name_input.insert(0,"comm")
    widget_list.append([{"widget":name_label},
                        {"widget":name_input,"name":"DP Name"}])  
    
    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}]) 

    #gamerule list
    gr_list = {"doImmediateRespawn":0,"doMobSpawning":0,"doTileDrops":0,"keepInventory":1,"mobGriefing":1}
    for key,value in gr_list.items():
        sub_gr_list = [] #holds the widgets for 1 for loop run
        
        if isinstance(value,int):
            check_var = tk.IntVar(WINDOW, value=value) #sets up the button var
            var1[key] = check_var
            
            gr_button = ttk.Checkbutton(WINDOW, text=key, #creates widget
                                    variable=check_var) 
            sub_gr_list.append({"widget":gr_button,"name":key})
        else:
            gr_label = ttk.Label(WINDOW, anchor=tk.E, #creates text
                        text=f"{key}: ")
            sub_gr_list.append({"widget":gr_label})

            gr_input = ttk.Entry(WINDOW, textvariable = tk.StringVar(WINDOW)) #creates input field
            gr_input.delete(0, tk.END)
            gr_input.insert(0, value)
            sub_gr_list.append({"widget":gr_input,"name":key})
        
        widget_list.append(sub_gr_list)

    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}])   
    
    #extra gamerules 
    gr_list = {"announceAdvancements":1,"doDaylightCycle":0,"doEntityDrops":0,
                   "doWeatherCycle":0, "naturalRegeneration":1,"randomTickSpeed":"0","showDeathMessages":1,"spawnRadius":"3"}
    for key,value in gr_list.items():
        sub_gr_list = [] #holds the widgets for 1 for loop run
        
        if isinstance(value,int):
            check_var = tk.IntVar(WINDOW, value=value) #sets up the button var
            var1[key] = check_var
            
            gr_button = ttk.Checkbutton(WINDOW, text=key, #creates widget
                                    variable=check_var) 
            sub_gr_list.append({"widget":gr_button,"name":key})
        else:
            gr_label = ttk.Label(WINDOW, anchor=tk.E, #creates text
                        text=f"{key}: ")
            sub_gr_list.append({"widget":gr_label})

            gr_input = ttk.Entry(WINDOW, textvariable = tk.StringVar(WINDOW)) #creates input field
            gr_input.delete(0, tk.END)
            gr_input.insert(0, value)
            sub_gr_list.append({"widget":gr_input,"name":key})
        
        widget_list.append(sub_gr_list) 

    #line
    line = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="-------------------------------------"
    )
    widget_list.append([{"widget":line,"columnspan":50}])   

    #if there should be states, items or both
    name = ttk.Label(
        WINDOW,
        anchor=tk.E,
        text="States and Items: "
    )

    combo = ttk.Combobox(textvariable=tk.StringVar(WINDOW))
    combo['values'] = ("Include States","Include Items","Include Both","Include None")
    combo.current(2)
    widget_list.append([{"widget":name},{"widget":combo,"name":"state_item"}])

    #resource pack
    check_var = tk.IntVar(WINDOW, value="1") #sets up the button var
    var1[key] = check_var
    
    gr_button = ttk.Checkbutton(WINDOW, text="Resource Pack", #creates widget
                            variable=check_var) 
    widget_list.append([{"widget":gr_button,"name":"resource_pack"}])

    #generate forward / backward buttons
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

## THE DISPLAY OF THE GUI ##



