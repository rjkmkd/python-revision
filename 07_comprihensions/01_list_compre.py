menu = [
    "Masala Chai",
    "Iced Lemon Tea",
    "Green Tea",
    "Iced Peeach Tea",
    "Ginger chai"
]

iced_tea = [tea for tea in menu if "Iced" in tea]
iced_tea = [my_tea for my_tea in menu if len(my_tea)==14]
print(iced_tea)