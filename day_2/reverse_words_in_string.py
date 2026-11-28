# Question 4: Reverse the Words in a String 🟡

# Reverse the order of words in a sentence without reversing the individual characters 
# of each word. Remove unnecessary spaces.
# Input: "  I love learning C#  "
# Expected output: "C# learning love I"


def reverse_string(string):

    strng = string.strip()

    word = ""

    whitespace = ""

    newString = ""

    for i in range((len(strng) - 1), -1, -1):
        
        if(strng[i] != " "):

            word += strng[i]

            whitespace = ""

        elif(strng[i] == " "):

            if(whitespace != " "):

                for j in range((len(word) - 1), -1, -1):

                    newString += word[j]

                whitespace = " "

                word = ""

                newString += " "

    for i in range((len(word) - 1), -1, -1):
    
        newString += word[i]  

    return newString


print(reverse_string("  I love learning C#  "))