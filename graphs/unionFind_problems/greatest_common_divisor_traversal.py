#Question -> https://neetcode.io/problems/greatest-common-divisor-traversal/question?list=allNC
#Example: [4,3,12] = True 

import collections

class UnionFind:
    def __init__(self, n):
        self.parent = {}
        self.rank = {}
        self.components = n

        for i in range(n):
            self.parent[i] = i
            self.rank[i] = 0

    #Find the parent
    def find(self, n):
        while n != self.parent[n]:
            self.parent[n] = self.parent[self.parent[n]]
            n = self.parent[n]
        return n

    def union(self, n1, n2):
        p1, p2 = self.find(n1), self.find(n2)

        if p1 == p2:
            return False

        #union by rank
        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
            self.rank[p1] += 1

        elif self.rank[p2] > self.rank[p1]:
            self.parent[p1] = p2
            self.rank[p2] += 1

        else:
            self.parent[p2] = p1
            self.rank[p1] += 1

        self.components -= 1

        return True



def greatest_common_divisor_traversal(nums:list[int]) -> bool:

    uf = UnionFind(len(nums))
    factor_index_map = collections.defaultdict(int) #factor : index(nums)

    for i, n in enumerate(nums):

        f = 2
        
        #finding prime factors 
        while f * f <= n:                #prime factors check can be done only till the square root of a number. For example: 32. We can just check till 6, that will cover all/most of the factors

            if n % f == 0:
                if f not in factor_index_map:
                    factor_index_map[f] = i
                else:
                    uf.union(i, factor_index_map[f])

                while n % f == 0:       #removing all non-prime factors 
                    n = n // f

            f += 1

        if n > 1:                    #There is a edge case where we can miss one prime factor. Example: [14, 21], we will miss 7. So this logic will catch it
            if n not in factor_index_map:
                factor_index_map[n] = i
            else:
                uf.union(i, factor_index_map[n])

    return uf.components == 1



#Unit Tests

print(greatest_common_divisor_traversal([14,21]))
print(greatest_common_divisor_traversal([5]))
print(greatest_common_divisor_traversal([4,2,22]))
print(greatest_common_divisor_traversal([7,11]))
print(greatest_common_divisor_traversal([32,64,2]))
print(greatest_common_divisor_traversal([14,21,35,10]))



#Union Find Data Structure Unit Testing

uf = UnionFind(5)
print(f"Parent relationship : {uf.parent}")
print(f"Ranking : {uf.rank}")

print(uf.union(0,1))
print(f"Parent relationship : {uf.parent}")
print(f"Ranking : {uf.rank}")



