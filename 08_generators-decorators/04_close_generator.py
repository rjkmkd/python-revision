def local_chai():
    # while True:
        yield "Masala Chai"
        yield "Ginger Chai"

def imported_chai():
    yield "Matcha"
    yield "Oolong"

def full_menu():
    yield from local_chai()
    yield from imported_chai()


stall = full_menu()
for _ in range(4):
    print(next(stall))

stall.close()

# for chai in full_menu():
#     print(chai)


# stall2 = local_chai()


# print(next(stall2))
# print(next(stall2))
# print(next(stall2))