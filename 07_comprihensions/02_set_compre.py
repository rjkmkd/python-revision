favourite_chais = [
    "Masala Chai", "Green Tea", "Masala Chai", "Lemon Tea", "Green Tea", "Elaichi Chai"
]

unique_chai = {chai for chai in favourite_chais if len(chai)==9}
# print(unique_chai)

recipes = {
    "Masala Chai" : ["ginger", "cardamom", "clove"],
    "Elaichi Chai" : ["cardamom", "milk"],
    "Spicy Chai" : ["ginger", "black pepper", "clove"],
}

# print(recipes.keys())
# print(recipes.values())

unique_spices = {spices for ingrediences in recipes.values() for spices in ingrediences}
print(unique_spices)