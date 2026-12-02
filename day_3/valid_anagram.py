# Question 8: Valid Anagram 
# Determine whether two strings contain exactly the same characters with the same frequencies.

# Input: s = "listen", t = "silent"
# Expected output: true

def check_validity_anagram(f_s, s_s):

    isValid_p = False

    if(len(f_s) != len(s_s)):

        return isValid_p

    if(f_s.strip() == s_s.strip()):

        return True

    f_s_char_count = {}

    s_s_char_count = {}

    for i in range(0, len(f_s), 1):

        f_s_char_count[f_s[i]] = (0 if f_s_char_count.get(f_s[i]) == None else f_s_char_count[f_s[i]]) + 1

    for i in range(0, len(s_s), 1):

        s_s_char_count[s_s[i]] = (0 if s_s_char_count.get(s_s[i]) == None else s_s_char_count[s_s[i]]) + 1

    for key in f_s_char_count.keys():

        if(f_s_char_count[key] == s_s_char_count[key]):

            isValid_p = True

        else:

            isValid_p = False

            break


    return isValid_p



print(check_validity_anagram("", ""))