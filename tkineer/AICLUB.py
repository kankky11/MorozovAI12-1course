import tkinter as tk

window = tk.Tk()
window.geometry("600x800")
window.resizable(False, False)
window.title("AI CLUB")
window.config(bg="#0B1025", pady=35, padx=10)

def sumbit():
    username = user_name.get()
    age_input = age.get()
    ai_input = label3.get()
    if username and age_input and ai_input:
        label4.config(text=f"АНКЕТА ПРИНЯТА! \nВаше имя: {username} \nВаш возраст: {age_input} \nИнтересующая сфера AI: {ai_input}",
                        bg="#1C1C46",
                        fg="light green",
                        height= 5)
    else:
        label4.config(text="Ошибка ввода. Заполните все поля.",
                        bg="#1C1C46",
                        fg="#8C403E")

def reset():
    user_name.delete(0, tk.END)
    age.delete(0, tk.END)
    label3.delete(0, tk.END)
    label4.config(text="Заполните анекту и нажмите кнопку",
                    font=("Arial", 10),
                    width= 30,
                    height= 3,
                    bg="#1C1C46",
                    fg="#7171B7")

label_title = tk.Label(window, text="AI CLUB",
                        font=("Arial", 28, "bold"),
                        fg="#061C75",
                        bg="#0B1025")
label_title.pack(pady=5)


label_register = tk.Label(window, text="Анкета участника",
                        font=("Arial", 14),
                        fg="white",
                        bg="#0B1025")
label_register.pack(pady=(0,20))

label_user = tk.Label(window, text="Введите имя пользователя",
                        font=("Arial", 10),
                        fg="white",
                        bg="#0B1025")
label_user.pack(pady=(0, 0))
user_name = tk.Entry(window, width=70, bg="#2C2C3A", fg="white")
user_name.pack(pady=(0, 20))

label_age = tk.Label(window, text="Введите возраст",
                        font=("Arial", 10),
                        fg="white",
                        bg="#0B1025")
label_age.pack(pady=(0, 0))
age = tk.Entry(window, width=70, bg="#2C2C3A", fg="white")
age.pack(pady=(0, 20))


label_ai = tk.Label(window, text="Введите интересующую сферу AI",
                        font=("Arial", 10),
                        fg="white",
                        bg="#0B1025")
label_ai.pack(pady=(0,0))
label3 = tk.Entry(window, width=70, bg="#2C2C3A", fg="white")
label3.pack(pady=(0, 20))

label4 = tk.Label(window, text="Заполните анекту и нажмите кнопку",
                    font=("Arial", 10),
                    width= 30,
                    height= 3,
                    bg="#1C1C46",
                    fg="#7171B7",)
label4.pack(pady=(0, 15))

send_btn = tk.Button(window, text="ОТПРАВИТЬ АНЕКТУ",
                        font=("Arial", 12),
                        fg="white",
                        bg="#4D68F0",
                        width= 35,
                        command=sumbit)
send_btn.pack()

reset_btn = tk.Button(window, text="Очистить поля",
                        font=("Arial", 12),
                        fg="white",
                        bg="#2C2C3A",
                        width= 35,
                        command=reset)
reset_btn.pack(pady=(10,0))





window.mainloop()