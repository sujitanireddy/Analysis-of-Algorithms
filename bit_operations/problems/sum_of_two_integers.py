"""
AND
OR 
XOR

    1
0   0   1
0   0   1
0   1   0

8   4   2   1

1
0   1   0   0   
0   1   1   1

1   0   1   1

11
Algo:
XOR with carry logic

Previous notes:

extract bit's one by one.
to get bit = XOR
to get carry = & | XOR
bit shift left | 

check if negetive if yes flip it by XOR to mask

mask = 0xFFFFFFFF
0x7FFFFFFF = 0111111.....


"""

def getSum(a: int, b: int) -> int:
    mask = 0xFFFFFFFF
    a = a & mask 
    b = b & mask
    res = 0
    carry = 0

    for i in range(32):

        a_bit = a & 1
        a = a >> 1

        b_bit = b & 1
        b = b >> 1

    bit = a_bit ^ b_bit ^ carry 
    
    if (a_bit == 1 and b_bit == 1) or (carry and (a_bit == 1 or b_bit == 1)):
        carry = 1
    else:
        carry = 0 
    
    res = res | (bit << i)

    if res > 0x7FFFFFFF:        #if res > 32-bit int then it's actually a neg number, so we subtract out so we end up with neg number
        res -= 0x100000000

    return res


