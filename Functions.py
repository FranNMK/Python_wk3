def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Args:
        price (float): The original price of the item (must be > 0).
        discount_percent (float): The discount percentage (0–100).
    
    Returns:
        float: Final price after discount (if >= 20%), else original price.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price


# --- Main Program ---
try:
    # Get user input
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Validation
    if price <= 0:
        print("Error: Price must be greater than 0.")
    elif discount_percent < 0 or discount_percent > 100:
        print("Error: Discount percent must be between 0 and 100.")
    else:
        # Calculate final price
        final_price = calculate_discount(price, discount_percent)

        # Print result
        if discount_percent >= 20:
            print(f"✅ Final price after {discount_percent}% discount: {final_price:.2f}")
        else:
            print(f"ℹ️ No discount applied. Final price: {final_price:.2f}")

except ValueError:
    print("❌ Invalid input! Please enter numeric values for price and discount.")
