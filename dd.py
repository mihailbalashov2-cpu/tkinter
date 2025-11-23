import tkinter as tk
from PIL import Image, ImageTk

win = tk.Tk()

#Название приложения
win.title('Числовая угадайка')

#Получаем фото и меняем
img = Image.open('title.png')
image = ImageTk.PhotoImage(img)
win.iconphoto(False, image)

#Работа с background
win.config(bg='grey')

#Size
win.geometry("500x600+100+200")
win.resizable(False,False)

label_1 = tk.Label(win, text="Hello!",
                   bg="black",
                   fg="white",
                   font=('Arial', 20, "bold"),
                   padx=40,
                   pady=40)
label_1.pack()

win.mainloop()