def get_price_category(price):
    if price < 50:
        return "Budget"
    elif price <=100:
        return "Mid-Range"
    else:
        return "Premium"
   
def get_stock_status(quantity):
    if quantity > 10:
        return "OK"
    else:
        return "LOW STOCK - Reorder needed"
   
def save_product(product_name, price, quantity, category, status):
    with open("inventory.txt", "a") as file:
        file.write(f"Product: {product_name} | price: {price} | Quantity: {quantity} | Category: {category} | Status: {status}\n")


while True:
    product_name = input("Enter product name: ")
    price = float(input("Enter product price (in pesos): "))
    quantity = int(input("Enter quantity in stock: "))


    category = get_price_category(price)
    status = get_stock_status(quantity)


    print("\nPrice Category: ", category)
    print("Stock Status: ", status)


    save_product(product_name, price, quantity, category, status)


    print("Product saved to inventory!\n")


    choice = input("Add another Product? (yes/no): ").strip().lower()


    if choice == "no":
        print("Inventory update Complete! Goodbye!")
        break
