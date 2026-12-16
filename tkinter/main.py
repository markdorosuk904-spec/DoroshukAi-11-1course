import tkinter as tk

window = tk.Tk()
window.title('09.12.2026')
window.geometry('400x500')

window.config(background='black')

def click():
    print(f'кнопка была нажата!')
    text_label.config(text='кнопка была нажата!')


welcome_label = tk.Label(window,text='09.12.2026')
welcome_label.pack(padx=10,pady=10)
welcome_label.config(background='indian red',
                    foreground='white',
                    font=('Arial',22,'bold'),
                    padx=60,
                    pady=30)

label = tk.Label(window,text='Дорошук Марк')
label.pack(padx=10,pady=10)
label.config(background='purple',
                    foreground='yellow',
                    font=('Arial',18,'bold'),
                    padx=60,
                    pady=30)

pp_label = tk.Label(window,text='ии-11/9')
pp_label.pack(padx=10,pady=10)
pp_label.config(background='blue',
                    foreground='white',
                    font=('Arial',34,'bold'),
                    padx=60,
                    pady=30,
                    width=20)

text_label = tk.Label(window,text='',
                        background='indian red',
                        foreground='white',
                        font=('Times New Roman',16),
                        padx=10,
                        pady=10)
text_label.pack()

text_button = tk.Button(window,text='нажать',
                        background='indian red',
                        foreground='white',
                        font=('Times New Roman',16),
                        padx=10,
                        pady=10,
                        command=click)
text_button.pack(pady=10)

def click():
    print(f'кнопка была нажата!')
    text_label.config(text='среда!')

text_button = tk.Button(window,text='нажать',
                        background='green',
                        foreground='white',
                        font=('Times New Roman',16),
                        padx=20,
                        pady=10,
                        command=click)
text_button.pack(pady=10)

text_button = tk.Button(window,text='сегодня срда!',
                        background='green',
                        foreground='white',
                        font=('Times New Roman',16),
                        padx=20,
                        pady=10,
                        command=click)
text_button.pack(pady=10)

text_button = tk.Button(window,text='',
                        background='green',
                        foreground='white',
                        font=('Times New Roman',16),
                        padx=20,
                        pady=10,
                        command=click)
text_button.pack(pady=10)


window.mainloop()