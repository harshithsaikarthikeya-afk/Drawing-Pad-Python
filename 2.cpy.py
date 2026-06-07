from tkinter import *

root = Tk()
root.title("Drawing Pad")
root.geometry("800x600")

canvas = Canvas(root, bg="white", width=800, height=550)
canvas.pack()

def draw(event):
    x = event.x
    y = event.y
    canvas.create_oval(x, y, x+3, y+3, fill="black", outline="black")

def clear_canvas():
    canvas.delete("all")

canvas.bind("<B1-Motion>", draw)

clear_btn = Button(root, text="Clear Screen", command=clear_canvas)
clear_btn.pack(pady=5)

root.mainloop()
