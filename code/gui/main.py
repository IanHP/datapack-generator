import tkinter as tk
import tkinter.ttk as ttk

#other modules
from gui.start import *

def gui_main():
    """Sets up the main window, and holds the main loop
    """
    #creates the window
    WINDOW = tk.Tk()

    #edit the window 
    WINDOW.geometry('500x500')
    WINDOW.title('Commission Generator by Sodium')

    #initial variables
    gr_list = {"doImmediateRespawn":0,"doMobSpawning":0,"doTileDrops":0,"keepInventory":1,"mobGriefing":1}

    #initial GUI
    gui_start(WINDOW,gr_list)

    #main loop
    WINDOW.mainloop()


