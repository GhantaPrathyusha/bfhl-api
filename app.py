import re

# User details
full_name = "john_doe"
dob = "17091999"
email = "john@xyz.com"
roll_number = "ABCD123"
user_id = f"{full_name.lower()}_{dob}"

# Ask for input
user_input = input("Enter data (comma-separated): ")
data_list = [item.strip() for item in user_input.split(",")]

# Initialize arrays
odd_numbers = []
even_numbers = []
alphabets = []
special_characters = []
total_sum = 0
concat_letters = ""

for item in data_list:
    if item.isdigit():
        number = int(item)
        total_sum += number
        if number % 2 == 0:
            even_numbers.append(item)
        else:
            odd_numbers.append(item)
    elif item.isalpha():
        alphabets.append(item.upper())
        concat_letters += item
    else:
        special_characters.append(item)

# Create the alternating caps string in reverse
concat_string = ""
reverse_letters = concat_letters[::-1]
for i, ch in enumerate(reverse_letters):
    if i % 2 == 0:
        concat_string += ch.upper()
    else:
        concat_string += ch.lower()

# Final response object
response = {
    "is_success": True,
    "user_id": user_id,
    "email": email,
    "roll_number": roll_number,
    "odd_numbers": odd_numbers,
    "even_numbers": even_numbers,
    "alphabets": alphabets,
    "special_characters": special_characters,
    "sum": str(total_sum),
    "concat_string": concat_string
}

# Print response
import json
print("\n🔹 Response:")
print(json.dumps(response, indent=2))
