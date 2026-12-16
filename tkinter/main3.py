# import tkinter as tk

# window = tk.Tk()
# window.config(background="red")

# def click():
#     name = name_entry.get()
#     welcome_Label.config(text=f'поздравляем!,{name}')

# def reset():
#     name_entry.delete(0,tk.END)

# welcome_Label = tk.Label(window,text="14.12.2026",
#                         font=('Arial',26,'bold',),
#                         foreground='green',
#                         background='red')
# welcome_Label.pack()

# name_entry = tk.Entry(window, font=('Arial',26,'bold',),)
# name_entry.pack()

# btn = tk.Button(window,text='позравляем!',
# #                  font=('Arial',26,'bold',),
#                 background='green',
#                 foreground='red',
#                 activebackground='gold',
#                 activeforeground='white',
#                 command=click)
# btn.pack()

# reset_btn = tk.Button(window,text='очистить поля',font=('Arial',26,'bold',),command=reset)
# reset_btn.pack

# window.mainloop()








import tkinter as tk

window = tk.Tk("AL CLUB")
window.config(background="#361644")
window.geometry("600x700")

def click():
    name = name_entry.get()
    age = age_entry.get()
    interestet = interestet_entry.get()

    welcome_label.config(text=f'анкета принята!,{name},{age},{interestet}')

def reset():
    name_entry.delete(0,tk.END)
    age_entry.delete(0,tk.END)
    interestet_entry.delete(0,tk.END)
    welcome_label.config(text='заполните анкету')

welcome_label = tk.Label(window,text="Al ClUB",
                        font=('Arial',26,'bold'),
                        foreground="#4D4239",
                        background='blue')
welcome_label.pack(pady=15)

name_label = tk.Label(window,text="введите имя",
                    font=('Arial',16),
                    foreground='white',
                    background='black')
name_label.pack()

name_entry = tk.Entry(window, font=('Arial',18))
name_entry.pack(pady=5)
age_label = tk.Label(window,text='введите возраст',
                    font=('Arial',16),
                    foreground='grey',
                    background='blue')
age_label.pack()

age_entry = tk.Entry(window,font=('Arial',18))
age_entry.pack(pady=5)

interest_label = tk.Label(window,text="введите область ии",
                        font=('Arial',16),
                        foreground='white',
                        background='beige')
interest_label.pack()

interestet_entry = tk.Entry(window,font=("Arial",18))
interestet_entry.pack(pady=5)

btn = tk.Button(window,text='отправить анкету',
                font=('Arial',16,'bold'),
                background='blue',
                foreground='white',
                command=click)
btn.pack(pady=15)
reset_btn = tk.Button(window,text='очистить поля',
                                font=('Arial',16),
                                command=reset)
reset_btn.pack()

window.mainloop()