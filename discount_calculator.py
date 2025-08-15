def calculate_discount(price, discount_percent):
    """Calculates the final price after applying a discount if it's 20% or more. """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price
            
# Get user input
try:
    original_price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))
    
    final_price = calculate_discount(original_price, discount_percent)
    
    if discount_percent >= 20:
        print(f"final price after {discount_percent}% discount: {final_price}")
    else:
        print(f"No discount applied. Original price: {final_price}")
            
except ValueError:
        print("Please enter valid numeric values for price and discount. ")