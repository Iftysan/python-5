from tkinter import *
from PIL import Image, ImageTk
root = Tk()
root.title("image")
root.geometry("600x600")
upload =  Image.open("cute.jpg")
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, height=500, width=500 )
label.place(x=50, y=0)
label2 = label(root, text="This is how you add image in your tkinter window")
label2.place(x=40, y=360)
root.mainloop()