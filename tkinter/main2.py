import tkinter as tk
import random
window = tk.Tk()
window.title("random project")
window.geometry("800x600")
window.resizable(False, False)
window.config(bg="black", padx=26,pady=26)

label = tk.Label(window,text='текст',
                font=('Arial',26),
                bg='black',
                fg='white')
label.pack(expand=True)

def button_click():
    label.config(text='кнопка нажата!')
    print("кнопка нажата!")

def reset():
    label.config(text='текст',
                fg='white')
    window.config(bg='black')
    print('сброс выполнен')

def randomize():
    num = random.randint(1,120)
    color = random.choice(["black","white","blue","red","yellow","green","purple"])
    text_color = "black" if color in ["white","yellow"] else "white"
    label.config(text=str(num),
    fg=text_color)
    window.config(bg=color)
    print(f"число:{num},цвет:{color}")

btn_Frame = tk.Frame(window,bg='black')
btn_Frame.pack(side='bottom', pady=20)
btn1 = tk.Button(window,text="нажать",
                command=button_click)
btn1.pack(side='left',padx=10)

btn2 = tk.Button(btn_Frame,
                text='рандомайзер',command=randomize)
btn2.pack(side='left',padx=10)

btn3 = tk.Button(btn_Frame,
                text="сброс",
                command=reset)
btn3.pack(side='left',padx=10)

window.mainloop()