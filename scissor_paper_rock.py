from tkinter import *
from PIL import Image
from PIL import ImageTk

#main window
root=Tk()
root.title("Rock scissors Paper")
root.configure(background="#9b59b6")

#picture
rock_img=ImageTk.PhotoImage(Image.open("rock-user.png"))
paper_img=ImageTk.PhotoImage(Image.open("paper-user.png"))
scissor_img=ImageTk.PhotoImage(Image.open("scissors-user.png"))
rock_img_comp=ImageTk.PhotoImage(Image.open("rock-user.png"))
paper_img_comp=ImageTk.PhotoImage(Image.open("paper-user.png"))
scissor_img_comp=ImageTk.PhotoImage(Image.open("scissors-user.png"))

#insert picture
user_label = Label(root,image=scissor_img)
comp_label=Label(root,img=scissor_img_comp)
comp_label.grid(row=1,column=0)
user_label.grid(row=1,column=4)
root.mainloop()