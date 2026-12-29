from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

w = Tk()
w.title("My photo album")
w.geometry("400x380")

label = Label(w,text = "My Photo Album",fg = "white",bg = "purple",width = 40)
label.pack(pady =10)
img_f = Image.open("images.jpg")
img_f = img_f.resize((300,180))

phot = ImageTk.PhotoImage(img_f)
pic = Label(w,image = phot)
pic.pack(pady = 5)

def show_msg ():
    messagebox.showinfo("My Photo Album","This is my photo album")

btn = Button(w,text = "Show Message",fg = "white",bg = "blue",command = show_msg)
btn.pack(pady = 5)

def show_info():
    top = Toplevel()
    top.title("Information")
    top.geometry("200x200")
    time = Label(top,text ="The image was taken in 2022" )
    time.pack(pady = 10)

    loc = Label(top,text = "The location is UK")
    loc.pack(pady = 10)


btn_2 = Button(w,text = "Show Info",fg = "white",bg = "red",command = show_info)
btn_2.pack(pady = 5)

w.mainloop()