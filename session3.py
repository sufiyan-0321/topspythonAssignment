1. # Declare four variables in Python: your age as an int, your height in centimeters as a float,
#  your name as a str, and whether you have a Spotify account as a bool. Print each variable and use the type() function to display its data type.

# Declare variables
age = 21                  # int
height = 172.5            # float (in centimeters)
name = "Sufiyan"          # str
has_spotify = True        # bool

# Print variables
print("Age:", age)
print("Height:", height)
print("Name:", name)
print("Has Spotify Account:", has_spotify)

# Print data types
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of name:", type(name))
print("Type of has_spotify:", type(has_spotify))

2. #Write a function total_cart_amount(prices) that takes a list of product prices as strings (like ['199.99', '49', '350.75']) and returns the total as a float. 
#Print the result for a sample Flipkart-style cart.<br><br><em><strong>Hint:</strong> Use float() to convert each string before summing.</em>

# Function to calculate the total cart amount
def total_cart_amount(prices):
    total = 0.0
    for price in prices:
        total += float(price)   # Convert string to float and add
    return total

# Sample Flipkart-style cart
cart_prices = ['199.99', '49', '350.75', '1200.50']

# Print the total amount
print("Cart Prices:", cart_prices)
print("Total Cart Amount:", total_cart_amount(cart_prices))

3. #Create a script that asks the user to input their cricket score as a string, converts it to an int, 
# and prints 'Half-century!' if the score is 50 or more, otherwise prints 'Keep going!'.<br><br><em><strong>Constraint:</strong> Use input(), int(), and if-else.</em>

# Ask the user to enter their cricket score
score = input("Enter your cricket score: ")

# Convert the input to an integer
score = int(score)

# Check the score
if score >= 50:
    print("Half-century!")
else:
    print("Keep going!")

4. #Given the variable is_premium = 'True' (as a string), write code to correctly convert it to a boolean value and print its type.
# <br><br><em><strong>Hint:</strong> The bool() function alone won’t work as expected. Think about string comparison.</em>

# String value
is_premium = "True"

# Convert string to boolean
is_premium = (is_premium == "True")

# Print the boolean value and its type
print(is_premium)
print(type(is_premium))