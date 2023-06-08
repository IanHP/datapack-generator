def destroy(widget_list):
    """Gets rid of every widget in the start section"""

    for row in widget_list:
        for widget in row:
            widget["widget"].destroy()
