tea_prices_inr = {
    "Masala Chai" : 40,
    "Green Tea" : 50,
    "Lemon Tea" : 200
}

tea_price_usd = {tea:f"{round(price/90, 2)} usd" for tea, price in tea_prices_inr.items()}

print(tea_price_usd)