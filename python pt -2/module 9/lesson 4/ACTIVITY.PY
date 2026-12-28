from tkinter import *
from tkinter import messagebox

w = Tk()
w.geometry("400x350")
w.title("My card")
title = Label(w, text="My Card",fg = 'white',bg = "yellow",width = 40 )
title.grid(row = 0,column = 0,columnspan = 2,padx = 10,pady = 10)

name_l = Label(w,text = "Name",fg = "grey",bg = "White")
name_l.grid(row = 1,column = 0,padx =10,pady =5)

name_ent = Entry(w,fg = "black",bg = "white")
name_ent.grid(row =1 ,column = 1,padx =10,pady =5)

about_l = Label(w,text = "About",fg = "grey",bg = "White")
about_l.grid(row =2,column =0,padx =10,pady =5)

about_ent = Entry(w,fg = "black",bg = "white")
about_ent.grid(row =2 ,column = 1,padx =10,pady =5)


frame = Frame(w,relief = RAISED,borderwidth = 2)
frame.grid(row = 3,column = 0,columnspan = 2,padx = 10,pady = 10)

about = Label(frame,text = "About",fg = "grey",bg = "White")
about.pack()
about_e2 = Text(frame,fg = "black",bg = "white",height =4,width =40)
about_e2.pack()


def card():
    name = name_ent.get()
    about = about_ent.get()
    u_about = about_e2.get("1.0",END).strip()

    card = f"Name: {name}\nAbout: {about}\nAbout me: {u_about}"
    messagebox.showinfo("My Card", card)
btn = Button(w,text = "Show Card",fg = "white",bg = "green",command = card)
btn.grid(row = 4,column = 0,columnspan = 2,padx = 10,pady = 10)
w.mainloop()