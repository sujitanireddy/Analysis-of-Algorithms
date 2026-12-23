#Question -> https://neetcode.io/problems/evaluate-division/question

"""
My initial approach was using UnionFind DS with capturing absolute values of the variables.
But that approach does not work, instead we have to do weighted UF (got this clarify from AI).

Never solved a weighted UF problem and weak with division. 

Even for coming to graph conclusion, I got a hint from AI but very subtle hint.

Division and math part I have to become more efficient so that I am not scrambling when these sorts of problems I encounter. 


Saw the DFS/BFS approach and it's so much simpler, the trick was in how to model your graph.

"""
import collections

#Weighted Union Find Approach
class UnionFind:
    def __init__(self, equations):
        self.parent = collections.defaultdict()
        self.rank = collections.defaultdict()
        self.weight = collections.defaultdict()

        for e in equations:
            for v in e:
                self.parent[v] = v
                self.rank[v] = 0
                self.weight[v] = 1 

    def find(self, n):
        w = 1
        while n != self.parent[n]:
            w *= self.weight[n]
            n = self.parent[n]
        return n, w

    def union(self, n1, n2, w):

        if n1 not in self.parent or n2 not in self.parent:
            return None, None

        p1,w1 = self.find(n1)
        p2,w2 = self.find(n2)

        if p1 == p2:
            return False

        #Union by rank
        if self.rank[p1] > self.rank[p2]:
            self.parent[p2] = p1
            self.weight[p2] = w1 / (w * w2)

        elif self.rank[p2] > self.rank[p1]:
            self.parent[p1] = p2
            self.weight[p1] = (w * w2) / w1

        else:
            self.parent[p2] = p1
            self.weight[p2] = w1 / (w * w2)
            self.rank[p1] += 1

        return True

    def same_component(self, n1, n2):

        if n1 not in self.parent or n2 not in self.parent:
            return None, None

        p1,w1 = self.find(n1)
        p2,w2 = self.find(n2)

        if p1 == p2:
            return w1, w2
        else:
            return None, None


def evaluate_division(equations:list[list[str]], values:list[float], queries:list[list[str]]) -> list[list[float]]:

    uf = UnionFind(equations)

    for i, e in enumerate(equations):

        n1 = e[0]
        n2 = e[1]
        w = values[i]

        uf.union(n1, n2, w)

    res = []
    for q in queries:

        q1 = q[0]
        q2 = q[1]

        v1, v2 = uf.same_component(q1, q2)

        if v1 == None:
            res.append(-1)
        else:
            res.append(v1/v2)

    return res


print(evaluate_division(equations = [["a","b"],["b","c"],["ab","bc"]], values = [4.0,1.0,3.25], queries = [["a","c"],["b","a"],["c","c"],["ab","a"],["d","d"]]))