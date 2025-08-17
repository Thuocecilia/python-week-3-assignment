#QUESTION 1
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        final_price=price * (discount_percent / 100)
        return final_price
    else:
        return price
    
    #QUESTION 2
price = float(input("Enter the price: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount_percent)
print("Final price after discount:", final_price)


if discount_percent >= 20:
    print("Final price after discount:")
else:
    print("No discount applied. Price remains:")
    
    
