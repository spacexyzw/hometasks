import tkinter as tk

def read_number():
    text = entry.get().strip().replace(",",".")
    try:
        return float(text)
    except ValueError:
        return None
    

def discount(percent):
    price = read_number()
    if price is None:
        show("Введіть ціну числом", "red")
        return
    if price < 0:
        show("Ціна не може бути від'ємною", "red")
        return
    saving = round(price*percent/100, 2)
    new_price = round(price-saving, 2)
    show(f"Зі знижкою {percent}%: {new_price} грн, економія {saving} грн", "black")

def show(text, color):
    result.config(text=text, fg=color)


root = tk.Tk()
root.title("Ціна зі знижкою")

label = tk.Label(root, text="Ціна, грн:", font=("Arial", 13))
label.grid(row=0, column=0, padx=8, pady=8)

entry = tk.Entry(root, font=("Arial", 13), width=10)
entry.grid(row=0, column=1, columnspan=2, padx=8, pady=8)

result = tk.Label(root, text="Введіть ціну і виберіть знижку", font=("Arial", 12))
result.grid(row=2, column=0, columnspan=3, padx=8, pady=8)

tk.Button(root, text="-10%", command=lambda: discount(10)).grid(row=1, column=0, padx=2, pady=2)
tk.Button(root, text="-20%", command=lambda: discount(20)).grid(row=1, column=1, padx=2, pady=2)
tk.Button(root, text="-30%", command=lambda: discount(30)).grid(row=1, column=2, padx=2, pady=2)
root.columnconfigure(0, weight=1, uniform="col")
root.columnconfigure(1, weight=1, uniform="col")
root.columnconfigure(2, weight=1, uniform="col")
entry.bind("<Return>", lambda event: discount(10))

entry.focus()
root.mainloop()