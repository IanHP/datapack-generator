import tkinter as tk
import tkinter.ttk as ttk

def save_data(widget_list, data):
    
    for row in widget_list:
        for widget in row:
            if "name" in widget.keys():
                if isinstance(widget["widget"], ttk.Checkbutton):
                    data[widget["name"]] = widget["widget"].state()
                elif isinstance(widget["widget"], ttk.Entry):
                    data[widget["name"]] = widget["widget"].get()
                elif isinstance(widget["widget"], ttk.Radiobutton):
                    data[widget["name"]] = widget["button_var"].get()
                elif isinstance(widget["widget"], tk.Text):
                    data[widget["name"]] = widget["widget"].get(1.0, tk.END)
            
    return data