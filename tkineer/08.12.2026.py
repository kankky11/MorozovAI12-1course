import tkinter as tk
window = tk.Tk()

window.title("ZXC")
window.geometry("500x600")
window.config(background="dark gray")

def click():
    print('Кнопка нажата!')
    button_label.config(text="Кнопка была нажата!",
                        font=("Arial", 14))

def reset():
    button1.config(text="Вернуть положение",
                    font=("Arial", 14))
    
name_label = tk.Label(window, text=("Морозов Егор"),
                background="dark gray",
                foreground="black",
                font=('Arial', 14, 'bold'),
                padx=20,
                pady=0
                )
name_label.pack(pady=10)

label1 = tk.Label(window, text=("ИИ-12/9"),
                background="dark gray",
                foreground="black",
                font=('Arial', 14, 'bold'),
                padx=20,
                pady=0
                )
label1.pack(pady=10)

button_label = tk.Label(window, text="Text")
button_label.pack()

button = tk.Button(window, text="Нажми на меня",
                    font=("Arial", 14),
                    background="green",
                    command=click
                    )
button.pack()

button1 = tk.Button(window, text="Сбросить",
                    font=("Arial", 14),
                    background="green",
                    command=reset
                    )
button1.pack()


window.mainloop()   