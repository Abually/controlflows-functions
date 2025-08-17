def calculate_discount(price, discount_percentage):
    """
    Create a function named calculate_discount(price, discount_percent) that calculates the final price after applying a discount.
     The function should take the original price (price) and the discount percentage (discount_percent) as parameters.
      If the discount is 20% or higher, apply the discount;
     otherwise, return the original price.
    """
    if discount_percentage >= 20:
        discount_amount = price * (discount_percentage / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

def main():
    # using the calculate_discount function
    original_price = 100.0
    discount_percent = 25.0
    final_price = calculate_discount(original_price, discount_percent)
    print(f"The final price after a {discount_percent}% discount on ${original_price} is: ${final_price:.2f}")

