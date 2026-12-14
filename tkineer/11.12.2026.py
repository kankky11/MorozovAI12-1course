import tkinter as tk

window = tk.Tk() # Создание окна приложения
window.geometry("800x600")
window.resizable(False, False)


def show_messange():
    messange = user_name.get()

    if messange == "":
        final_label.config(text="Введите имя пользователя!",
                            foreground="red")
    else:
        final_label.config(text=f"Здравствуйте, {messange}",
                            foreground="black")

def reset():
    user_name.delete(0, tk.END)
    final_label.config(text="")

welcome_label = tk.Label(window, text="Форма регистрации",
                            font=("Arial", 26, "bold"),
                            padx=10,
                            pady=10)
welcome_label.pack()



user_label = tk.Label(window, text="Укажите имя пользователя: ",
                            font=("Arial", 16))
user_label.pack()


user_name = tk.Entry(window) # Создание поля регистрации
user_name.pack()


final_label = tk.Label(window, text="",
                        font=("Arial", 16))
final_label.pack()


send_btn = tk.Button(window, text="Отправить",
                        command=show_messange)
send_btn.pack()

reset_btn = tk.Button(window, text="Очистить поле",
                        command=reset)
reset_btn.pack()


window.mainloop() # Зацикливает приложение