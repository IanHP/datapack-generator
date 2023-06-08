from tkinter import *
from tkinter.ttk import *

def comm_gen():
    #creates the window
    window = Tk()

    #edit the window generally 
    window.geometry('1000x500')
    window.title('TEST')

    #create radio buttons
    for value in range(0,5):
        text = f"Button {value}"
        button = Radiobutton(text=text, variable = "1", value = value)
        button.pack()

    #create a label
    label = Label(
        window,
        anchor=CENTER,
        text="submit"
    )
    label.pack()
    
    #create a button
    button = Button(
        window,
        text="Click me!",
        command=label.destroy
    )
    button.pack()
    
    #create a checkbox
    for value in range(0,5):
        text = f"Check {value}"
        variable = f"check {value}"
        button = Checkbutton(text=text, variable = variable)
        button.pack()

    #create a 'combobox' or list of possible entries
    combo = Combobox(textvariable="n")
    combo['values'] = ("1","2","3")
    combo.current(0)
    combo.pack()

    #create an entry (small text entry field)
    entry = Entry(window, text = 'Username')
    entry.pack()

    #create a large entry (large text entry field)
    text = Text(window, heigh=5, width = 52)
    text.pack()

    #create a multi line message
    label = Message(window, text = "MESSAGEMESSAGEMESSAGEMESSAGE")
    label.pack()
    
    #create list of numbers
    spinbox = Spinbox(window,from_=0,to=100)
    spinbox.pack()

    #create progress bar
    progressbar = Progressbar(window,orient=HORIZONTAL,length=100,mode='determinate')
    progressbar.pack()
    progressbar['value'] = 70

    #CREATE AN UPPER MENU
    #create menubar
    menubar = Menu(window)

    #create a section
    save = Menu(menubar, tearoff=0)
    menubar.add_cascade(label="save", menu=save)
    save.add_command(label = "save", command=None)
    save.add_command(label = "Exit", command=window.destroy)
    window.config(menu=menubar)

    #ensure the window doesnt dissapear, should be at the end
    window.mainloop()