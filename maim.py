import tkinter as tk
from PIL import Image, ImageTk
Width = 740
Height = 525

def scree2():
    window2 = tk.Toplevel(window)
    window2.title("Happy Birthday Appa!")
    window2.geometry(f"{Width}x{Height}")

    image2 = Image.open("3rd screen.png")
    image_resized2 = image2.resize((Width, Height))
    photo2 = ImageTk.PhotoImage(image_resized2)

    label2 = tk.Label(window2, image=photo2)
    label2.image = photo2      # Keep a reference
    label2.pack()

    button1 = tk.Button(window2, text="Next!", command=scree3)
    button1.place(x=670,y=450)


def scree3():
    window3 = tk.Toplevel(window)
    window3.title("Happy Birthday Appa!")
    window3.geometry(f"{Width}x{Height}")

    image3 = Image.open("5 screen.png")
    image_resized3 = image3.resize((Width, Height))
    photo3 = ImageTk.PhotoImage(image_resized3)

    label3 = tk.Label(window3, image=photo3)
    label3.image = photo3      # Keep a reference
    label3.pack()

    button2 = tk.Button(window3, text="Next!", command=scree4)
    button2.place(x=670,y=450)

def scree4():
    window4 = tk.Toplevel(window)
    window4.title("Happy Birthday Appa!")
    window4.geometry(f"{Width}x{Height}")

    image4 = Image.open("letter (2).png")
    image_resized4 = image4.resize((Width, Height))
    photo4 = ImageTk.PhotoImage(image_resized4)

    label4 = tk.Label(window4, image=photo4)
    label4.image = photo4      # Keep a reference
    label4.pack()

    button3 = tk.Button(window4, text="Next!", command=scree5)
    button3.place(x=670,y=450)



def scree5():
    window5 = tk.Toplevel(window)
    window5.title("Happy Birthday Appa!")
    window5.geometry(f"{Width}x{Height}")

    image5 = Image.open("letter of the bd.png")
    image_resized5 = image5.resize((Width, Height))
    photo5 = ImageTk.PhotoImage(image_resized5)

    label5 = tk.Label(window5, image=photo5)
    label5.image = photo5      # Keep a reference
    label5.pack()

    button4 = tk.Button(window5, text="Open to read!", command=screen6)
    button4.place(x=345,y=450)


def screen6():
    window6 = tk.Toplevel(window)
    window6.title("Happy Birthday Appa!")
    window6.geometry(f"{Width}x{Height}")

    image6 = Image.open("letter.png")
    image_resized6 = image6.resize((Width, Height))
    photo6 = ImageTk.PhotoImage(image_resized6)

    label6 = tk.Label(window6, image=photo6)
    label6.image = photo6      # Keep a reference
    label6.pack()

    button5 = tk.Button(window6, text="Next!", command=scree7)
    button5.place(x=670,y=450)

def scree7():
    window7 = tk.Toplevel(window)
    window7.title("Happy Birthday Appa!")
    window7.geometry(f"{Width}x{Height}")

    image7 = Image.open("7.png")
    image_resized7 = image7.resize((Width, Height))
    photo7 = ImageTk.PhotoImage(image_resized7)

    label7 = tk.Label(window7, image=photo7)
    label7.image = photo7      # Keep a reference
    label7.pack()

    button6 = tk.Button(window7, text="Next!", command=scree1)
    button6.place(x=670,y=450)
    

    e
window = tk.Tk()
window.title("Happy Birthday Appa!")
window.geometry(f"{Width}x{Height}")
image = Image.open("1st screen.png")
image_resized = image.resize((Width, Height))
photo = ImageTk.PhotoImage(image_resized)
label = tk.Label(window, image=photo)
label.pack()
button = tk.Button(window, text="Click Me!", command=scree2)
button.place(x=345,y=450)




window.mainloop()