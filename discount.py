def calculate_discount(price, discount_percent):
    # Check if the discount is 20% or higher
    if discount_percent >= 20:
        # Calculate the discount amount
        discount_amount = price * (discount_percent / 100)
        # Calculate and return the final price
        original_price = price - discount_amount
        return original_price
    else:
        # Return the original price if the discount is too low
        return price

# --- User Input Section ---

# Use a try-except block to handle invalid input
try:
    # Prompt the user for the original price and discount percentage
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))

    # Calculate the final price using the function
    final_price = calculate_discount(original_price, discount_percentage)

    # Print the result to the user
    if final_price < original_price:
        print(f"The final price after the {discount_percentage}% discount is: shs.{final_price:.2f}")
    else:
        print(f"The discount of {discount_percentage}% is too low. No discount was applied.")
        print(f"The original price is:  price {original_price:.2f}")

except ValueError:
    # Print an error message if the input is not a valid number
    print("Invalid input. Please enter valid numbers for the price and discount percentage.")