def order_chai():
    print("Wellcome sir! please give me your order")
    order = yield
    while True:
        print(f"....prepairing #{order}")
        order = yield

stall = order_chai()

next(stall)


stall.send("Masala Tea")

stall.send("Green tea")

user2 = order_chai()

next(user2)
user2.send("Lemon Tea")
