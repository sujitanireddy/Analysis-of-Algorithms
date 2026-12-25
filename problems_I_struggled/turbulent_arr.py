"""
Question -> https://neetcode.io/problems/longest-turbulent-subarray/question

First time approach: Dec 24th
Time: 25 Mins

Voice Notes: So when I first time solve this problem, I was trying to read the entire description and had a hard time formalizing what the question was actually asking. So started panicking a bit to get to the right understanding of the question in the first place. I saw even an odd, I saw greater than less than symbols, and it was confusing on what the question was asking. So that I took little proper 15 minutes just to figure out what the question has to do and was not able to. So once greater than less than word I saw, I quickly understood what the problem is asking, and first I was thinking dynamic programming solution would work, but the logic in my brain was very complex to build it because we have to compare less than greater than science between two numbers and going. So I was thinking more about how to do it, and sliding window made sense, and I quickly was able to formalize a problem with O of N time and O of N space, basically I save the comparisons in an array, and then the right logic for that, but even in my brain I solved it and was able to tell every condition writing those conditions down for the O of N time also, I needed help from AI to get those. and the once I saw the condition, it made perfect sense. I was not thinking about comparing the side by side element and moving left pointers, I made a mistake of directly comparing only left and right pointers and going, which was a wrong approach, and the next day on December 25th, I tried to write this problem in O of one time, which again took a lot of help from Claude. It didn't give me the answer, but it gave me questions where I could think about and write down and finally was able to come up with the conditions by sort of testing and iteratively solving it. Again, I was able to come up with the solution theoretically, saying that hey, we need a previous pointer to tell us which previous sign was there, and on and on.
"""

#Find the length longest arr were the comparison sings flip between two adj numbers

def longest_turbulent_arr(arr:list[int]) -> int:

    L = 0
    curr = prev = ""
    res = 1

    for R in range(1, len(arr)):

        if arr[R] < arr[R - 1]:
            curr = ">"

        elif arr[R] > arr[R - 1]:
            curr = "<"

        #conditions to move the L pointer

        if arr[R] == arr[R - 1]:
            L = R

        elif curr == prev:
            L = R - 1

        prev = curr
        res = max(res, (R - L) + 1)

    return res

#Unit Tests

print(longest_turbulent_arr(arr = [4,5,1,2,6,8]))
print(longest_turbulent_arr(arr = [1]))
print(longest_turbulent_arr(arr = [4,5]))
print(longest_turbulent_arr(arr = [0,0,0,0]))

