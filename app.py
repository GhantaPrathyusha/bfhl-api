from flask import Flask, request, jsonify

app = Flask(__name__)

def alternating_caps(s):
    result = ""
    upper = True
    for c in s:
        if upper:
            result += c.upper()
        else:
            result += c.lower()
        upper = not upper
    return result

@app.route('/bfhl', methods=['POST'])
def bfhl():
    try:
        data = request.json.get("data")
        if not data or not isinstance(data, list):
            return jsonify({"is_success": False, "message": "Invalid or missing 'data' in JSON"}), 400

        # User info as per spec
        FULL_NAME = "john_doe"
        DOB = "17091999"
        EMAIL = "john@xyz.com"
        ROLL_NUMBER = "ABCD123"

        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_characters = []
        total_sum = 0

        concat_alpha_chars = ""

        for item in data:
            if item.isdigit():  # If whole item is digit string
                num = int(item)
                total_sum += num
                if num % 2 == 0:
                    even_numbers.append(str(num))
                else:
                    odd_numbers.append(str(num))
            elif item.isalpha():  # If whole item is alphabet string
                alphabets.append(item.upper())
                concat_alpha_chars += item
            else:
                # For mixed or special characters, analyze char by char
                for ch in item:
                    if ch.isalpha():
                        alphabets.append(ch.upper())
                        concat_alpha_chars += ch
                    elif ch.isdigit():
                        num = int(ch)
                        total_sum += num
                        if num % 2 == 0:
                            even_numbers.append(str(num))
                        else:
                            odd_numbers.append(str(num))
                    else:
                        special_characters.append(ch)

        # reverse the concatenated alphabets and alternate caps
        rev_concat = concat_alpha_chars[::-1]
        concat_string = alternating_caps(rev_concat)

        response = {
            "is_success": True,
            "user_id": f"{FULL_NAME}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string
        }
        return jsonify(response), 200

    except Exception as e:
        return jsonify({"is_success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
