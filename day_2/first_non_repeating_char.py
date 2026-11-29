# Question 6: First Non-Repeating Character 🟢
# Return the index of the first character that occurs exactly once in a string. Return -1 if none exists.
# Input: "swiss"
# Expected output: 1
# Explanation: w is the first non-repeating character

def first_non_repeating_char(string):

    strng = string.strip()

    chars = {}

    for i in range(0, len(strng), 1):

        if(strng[i] in chars):

            chars[strng[i]] += 1

        else:

            chars[strng[i]] = 1

    # print(chars)

    for key, value in chars.items():

        if(value == 1):

            return f"1 \n {key} is the first non-repeating character"

    return "-1"


print(first_non_repeating_char("swiss"))