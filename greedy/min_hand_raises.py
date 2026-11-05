#This was a question asked in your google onsite interview 
#Question -> Given a piano where you can only use one hand to play. You will place your hand on the piano and can play the five keys. In order to play a key which is not in range you will have to raise your hand. Find the minimum number of hand raises to play all the keys in given order.

"""
#My initial though process, but it will break for this input [5,1,9], should think about how to build intuition for solving these problems
def min_hand_raises(keys: list[int]) -> int:

    if not keys:
        return 0

    hand_moves = 0
    first_key = keys[0]
    curMin = first_key - 4
    curMax = first_key + 4

    for i in range(1, len(keys)):

        if not curMin <= keys[i] <= curMax:
            hand_moves += 1
            curMin = keys[i] - 4
            curMax = keys[i] + 4

    return hand_moves


#Unit Tests
print(min_hand_raises(keys = [5,1,9]))
"""

"""
Saw the solution and the catch is if you subtract and add 4 the window actually becomes 9, but in reality it is only 5.

So when you take 5, you are saying that the range is from 1 2 3 4 <- 5 -> 6 7 8 9 that's correct, but when you go to 1 now the range should be updated,

while also keeping the first range inclusive so that suggests that we update the window every step and for a window there is upper and lower bounds, so we

need two variables. 

So when at one the lower bound should become 1 and upper bound to 5.

"""

def min_hand_raises(keys: list[int]) -> int:

    if not keys:
        return 0

    hand_moves = 0

    curr_min = keys[0]
    curr_max = keys[0]

    for i in range(1, len(keys)):

        curr_min = min(keys[i], curr_min)
        curr_max = max(keys[i], curr_max)

        if curr_max - curr_min > 4:
            hand_moves += 1
            curr_min = curr_max = keys[i]

    return hand_moves

#Unit Tests
print(min_hand_raises(keys = [5, 1, 9]))
            

        

    