import tkinter as tk
import random

window = tk.Tk()
window.title("игровой клуб")
window.geometry("500x700")
window.config(background="#440F82")

colors = ["красный","зеленый","синий"]
color = random.choice(colors)

number = random.randint(1,10)
computer = random.choice(["камень","ножницы","бумага"])

results = []

def click():
    guess = color_entry.get().lower()

    if guess == color:
        color_label.config(text="ты угадал цвет!")
        results.append("угадай цвет: победа!")
    else:
        color_label.config(text="не угадал! Был цвет: " + color)
    results_text = ""
    for res in results:
        results_text = results_text + res + "\n"

    results_label.config(text=results_text)


def click2():
    guess = int(number_entry.get())

    if guess == number:
        number_label.config(text="Ты угадал число!")
        results.append("Угадай число: победа")
    elif guess < number:
        number_label.config(text="Число меньше!")


def click3():
    guess = game_entry.get().lower()

    if guess == computer:
        game_label.config(text="Ничья! Компьютер выбрал " + computer)
    elif guess == "камень" and computer == "ножницы":
        game_label.config(text="Ты победил! Компьютер выбрал " + computer)
        results.append("Камень,ножницы,бумага: победа")
    elif guess == "ножницы" and computer == "бумага":
            game_label.config(text="Ты победил! Компьютер выбрал " + computer)
            results.append("Камень,ножницы,бумага: победа")
    elif guess == "бумага" and computer == "камень":
                game_label.config(text="Ты победил! Компьютер выбрал " + computer)
                results.append("Камень,ножницы,бумага: победа")
    else:
        game_label.config(text="Ты проиграл! Компьтер выбрал " + computer)

title_label = tk.Label(window,text="игровой клуб",
                        font=('Arial',24,'bold'),
                        foreground="#F8F1FE",
                        background="#1E3FAB")
title_label.pack(pady=10)


color_label = tk.Label(window,text="угадывай цвет:красный, синий или зеленый",
                    font=('Arial',12),
                    foreground="#6D856A",
                    background="#93410E")
color_label.pack(pady=5)

color_entry = tk.Entry(window,font=('Arial',14))
color_entry.pack()

color_btn = tk.Button(window,text="Проверить цвет",
                    command=click)
color_btn.pack(pady=5)


number_label = tk.Label(window,text="угадай число от 1 до 10",
                        font=("Arial",12),
                        foreground="white",
                        background="blue")
number_label.pack(pady=5)

number_entry = tk.Entry(window,font=("Arial",14))
number_entry.pack()

number_btn = tk.Button(window,text="проверить число",
                    command=click2)
number_btn.pack(pady=5)


game_label = tk.Label(window,text="камень,ножницы,бумага",
                    font=("Arial",12),
                    foreground="white",
                    background="blue")
game_label.pack(pady=5)


game_entry = tk.Entry(window,font=("Arial",14))
game_entry.pack()

game_btn = tk.Button(window,text="Играть",
                    command=click3)
game_btn.pack(pady=5)

results_label = tk.Label(window,text="Результаты:",
                        font=("Arial",14,"bold"),
                        foreground="white",
                        background="blue")
results_label.pack(pady=10)

window.mainloop()