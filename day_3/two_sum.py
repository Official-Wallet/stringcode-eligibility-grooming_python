# Question 7: Two Sum 

# Given an integer array and a target value, return
# the indices of two distinct elements whose sum equals the target.
# Input: nums = [2, 7, 11, 15], target = 9
# Expected output: [0, 1]

def sum(arr, t):

    indcs = []

    isFound = False

    for outr in range(0, len(arr), 1):

        for inr in range((outr + 1), len(arr), 1):

            if((arr[outr] + arr[inr]) == t):

                indcs.append(outr)

                indcs.append(inr)

                isFound = True

                break

        if(isFound):

            break

    return indcs

print(sum([2, 7, 11, 15], 9))