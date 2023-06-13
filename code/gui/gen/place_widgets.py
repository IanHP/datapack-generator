import tkinter as tk 
import tkinter.ttk as ttk 

def place_widgets(WINDOW, widget_list):
    """Places all of the widgets in inputted list

    Args:
        widget_list (list, 2d): a list of rows, that hold widgets in each one. Widgets are dictionaries with info about them and how they should be places.
    """

    #detects erors
    if isinstance(widget_list, list):
        if len(widget_list) > 0:
            for row_index,row in enumerate(widget_list):
                if isinstance(row, list):
                    if len(row) > 0:  
                        for column_index,column in enumerate(row):
                            if isinstance(column, dict):
                                if "widget" in column.keys():
                                    pass
                                else:
                                    raise Exception(f"widget in row {row_index} and column {column_index} in widget list must include a key called 'widget'")
                            else:
                                raise Exception(f"widget in row {row_index} and column {column_index} in widget list must be a dictionary")
                    else:
                        raise Exception(f"row {row_index} in widget list must have at least 1 entry")
                else:
                    raise Exception(f"row {row_index} in widget list must be a list")
        else:
            raise Exception("Widget list var must have at least 1 entry")
    else:
        raise Exception("Widget List var must be a list")



    #places widgets
    for row_index,row in enumerate(widget_list):
        for column_index,widget in enumerate(row):
            rowspan = 1
            columnspan = 1
            if "rowspan" in widget.keys():
                rowspan = widget["rowspan"]
            if "columnspan" in widget.keys():
                columnspan =  widget["columnspan"]

            widget["widget"].grid(column=column_index, row=row_index, sticky=tk.W, pady=2, rowspan=rowspan, columnspan=columnspan)
    

    #makes it kinda swoopy
    col_count, row_count = WINDOW.grid_size()

    for col in range(col_count):
        WINDOW.columnconfigure(col, weight=30)

    #for row in range(row_count):
        #WINDOW.rowconfigure(row, weight=1)