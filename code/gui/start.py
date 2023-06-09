import tkinter as tk
import tkinter.ttk as ttk
import numpy as np

from gui.gen.place_widgets import *
from gui.gen.destroy import *
from gui.gen.save_data import *
from gui.end import *
from gen.start import *



## LIST OF FUNCTIONS USED IN THIS GUI ##
def start_gamerule_expand(WINDOW, widget_list,gr_list):
    """Used for the gamerule expand button. Toggles extra gamerules off and on"""
    
    #destroy the start func
    destroy(widget_list)

    #set new button list
    if len(gr_list) < 6:
        gr_list = {"announceAdvancements":1,"doDaylightCycle":0,"doEntityDrops":0,"doImmediateRespawn":0,
                   "doMobSpawning":0,"doTileDrops":0,"doWeatherCycle":0,"keepInventory":1,"mobGriefing":1,
                   "naturalRegeneration":1,"randomTickSpeed":"0","ShowDeathMessages":1,"spawnRadius":"3"}
    else:
        gr_list = {"doImmediateRespawn":0,"doMobSpawning":0,"doTileDrops":0,"keepInventory":1,"mobGriefing":1}

    #create it again
    gui_start(WINDOW, gr_list)


def next_page(WINDOW, widget_list):

    #save all of the data
    data = save_data(widget_list)

    #reset this page
    destroy(widget_list)

    #Generate the datapack
    start_gen(WINDOW, data)

## LIST OF FUNCTIONS USED IN THIS GUI ##




## THE DISPLAY OF THE GUI ##
#here so that the IntVars load correctly :/
var1 = {}

def gui_start(WINDOW,gr_list):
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
    widget_list.append([{"widget":title,"columnspan":10,"rowspan":1}])

    #name of datapack
    name_label = ttk.Label(WINDOW, anchor=tk.E, #creates text
                text=f"DP Name (no _dp): ")

    name_input = ttk.Entry(WINDOW, textvariable = "test") #creates input field
    name_input.insert(0,"test")
    widget_list.append([{"widget":name_label,"name":"DP Name","columnspan":1,"rowspan":1},
                        {"widget":name_input,"name":"DP Name","columnspan":1,"rowspan":1}])  

    #gamerule list
    for key,value in gr_list.items():
        sub_gr_list = [] #holds the widgets for 1 for loop run
        
        if isinstance(value,int):
            check_var = tk.IntVar(WINDOW, value=value) #sets up the button var
            var1[key] = check_var
            
            gr_button = ttk.Checkbutton(WINDOW, text=key, #creates widget
                                    variable=check_var) 
            sub_gr_list.append({"widget":gr_button,"name":key,"columnspan":1,"rowspan":1})
        else:
            gr_label = ttk.Label(WINDOW, anchor=tk.E, #creates text
                        text=f"{key}: ")
            sub_gr_list.append({"widget":gr_label,"name":key,"columnspan":1,"rowspan":1})

            gr_input = ttk.Entry(WINDOW, textvariable = key) #creates input field
            sub_gr_list.append({"widget":gr_input,"name":key,"columnspan":1,"rowspan":1})
        
        widget_list.append(sub_gr_list)
        
    #expand gamerule list button
    expand_button = tk.Button(
        WINDOW,
        text="Expand Gamerule",
        command=lambda: start_gamerule_expand(WINDOW, widget_list, gr_list)
    )
    widget_list.append([{"widget":expand_button,"columnspan":1,"rowspan":1}])


    #generate forward / backward buttons
    back_button = ttk.Button(
        WINDOW,
        text="Exit",
        command=WINDOW.destroy
    )
    front_button = ttk.Button(
        WINDOW,
        text="-->",
        command=lambda: next_page(WINDOW, widget_list,)
    )
    widget_list.append([{"widget":back_button,"columnspan":1,"rowspan":1}, 
                        {"widget":front_button,"columnspan":1,"rowspan":1}])

    #place everything
    place_widgets(WINDOW, widget_list)

## THE DISPLAY OF THE GUI ##



