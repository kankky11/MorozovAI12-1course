import tkinter as tk
import random

window = tk.Tk()
window.title("Random project")
window.geometry("800x600")
window.resizable(False, False)
window.config(background="black",
                padx=26,
                pady=26)

label = tk.Label(window, text="Текст",
                font=("Arial", 26),
                background="black",
                foreground="white")
label.pack()

def click():
    label.config(text="Кнопка нажата!")
    print("Кнопка нажата!")

def reset():
    label.config(text="Текст",
                background="black",
                foreground="white")
    window.config(background="black")
    print("«Сброс»")

def randomizer():
    number = random.randint(1, 200)
    colors = {"чёрный": "black", "белый": "white", "синий": "blue",
            "красный": "red", "жёлтый": "yellow", "зелёный": "green",
            "фиолетовый": "purple"}
    color_name = random.choice(list(colors))
    window.config(background=colors[color_name])
    label.config(background=colors[color_name])
    if color_name in ("белый", "жёлтый"):
        label.config(foreground="black")
    else:
        label.config(foreground="white")
    label.config(text=f"Случайное число: {number}")
    print(f"Число: {number}, цвет: {color_name}")

button = tk.Button(window, text="Нажать",
                font=("Arial", 14),
                command=click)
button.pack(pady=5)

button1 = tk.Button(window, text="«Сброс»",
                    font=("Arial", 14),
                    command=reset)
button1.pack(pady=5)

button2 = tk.Button(window, text="«Рандомайзер»",
                    font=("Arial", 14),
                    command=randomizer)
button2.pack(pady=5)
window.mainloop()