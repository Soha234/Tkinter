from tkinter import *

window = Tk()
window.title('Tkinter Sample Window')
window.geometry('350x300')

#Label
greeting = Label(text='Hello User', fg='black', bg='yellow')
greeting.pack()

#Button
button = Button(text='Click Me', fg='red', bg='lightgreen')
button.pack()

#Entry
entry = Entry(width='50', fg='black', bg='orange')
entry.pack()

frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()

label = Label(master=frame, text='Same Frame', bg='Lightblue')
label.pack()

textbox = Text(fg='brown', bg='beige')
textbox.pack()

window.mainloop()