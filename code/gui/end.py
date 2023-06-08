
import tkinter as tk
import tkinter.ttk as ttk

from gui.gen.place_widgets import *
def end_gui(WINDOW):
    #setup up main variables
    widget_list = [] #list of every widget. 1d = each row. 2d = each widget

    #title text
    end_text = ttk.Label(WINDOW, text="Datapack Generated!",
                         font=("Helvetica","16"))
    widget_list.append([{"widget":end_text,"columnspan":1,"rowspan":1}])

    #close button
    close_button = ttk.Button(WINDOW, text="Exit",
                              command=WINDOW.destroy)
    widget_list.append([{"widget":close_button,"columnspan":1,"rowspan":1}])



    #place widgets
    place_widgets(WINDOW, widget_list)
