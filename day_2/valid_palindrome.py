# Question 5: Valid Palindrome 🟢
# Determine whether a string reads the same forward and backward, ignoring spaces, punctuation and letter casing.
# Input: "A man, a plan, a canal: Panama"
# Expected output: true

def palindrome(string):

    strng = string.strip().lower()

    p_m = ".,;:!?'\"`()[]}{<>/\\|-–—_=+*&%$#@^~…•·‚„“”‘’«»‹›¡¿‽‡†§¶©®™°¢£€¥₹₦"

    p_s = ""

    c_s = ""

    for i in range(0, len(strng), 1):

        if((strng[i] in p_m) or strng[i] == " " ):

            continue

        else:

            p_s += strng[i]


    for i in range((len(p_s) - 1), -1, -1):

        c_s += p_s[i]

    return p_s == c_s


print(palindrome("A man, a plan, a canal: Panama"))