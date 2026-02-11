def serve_chai():
    yield "Cup 1: Masala Chai"
    yield "Cup 2: Ginger Chai"
    yield "Cup 3: Elaichi Chai"
    

stall = serve_chai() # stall holds the reference to the function serve_chai()

# print(stall)

# for cup in stall:
#     print(cup)


print(next(stall))

for i in range(0,5):
    print(i)


print(next(stall))
