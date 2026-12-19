#question -> https://neetcode.io/problems/accounts-merge/question

"""
So first attempt when I solved this problem. First I spent a lot of time in hash map
approach. Then for a brief second I thought it can be a graph, but I thought graph is too
complicated for this. We can solve it through hash maps. So I thought of building two hash
maps and doing like lookups and solving this problem. And after 15 minutes I looked at the
first hint and the hint pointed me to a graph because it said vertices. So once I drew the
emails as vertices and joined them, and I realized okay that's how we can join it, and I
was thinking I'll keep a separate hash map to have the name and emails written down. and
do depth first search to sort of join these accounts but I'm not in the time in the
twenty-five minutes I was not able to implement the code and this is the code I've written
so far.

Notes:
- common email

{
(neet@gmail.com, neet) : neet@gmail.com, neet_dsa@gmail.com
(alice@gmail.com, alice): alice@gmail.com
(bob@gmail.com , neet) : bob@gmail.com
}
if already present in hashmap -> merge them

neet@gmail.com: 

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        adjList = defaultdict(list)
        name_email_map = defaultdict(list)

        for account in accounts:
            adjList[account[1]] = [account[1]]
            #print(adjList)
            for i in range(2, len(account)):
                adjList[account[1]].append(account[i])
        
        print(adjList)

        for account in accounts:
            for i in range(1, len(account)):
                name_email_map[account[0]].append(account[i])

        print(name_email_map)

        def dfs(email):
            pass


        for key in adjList.keys():
            dfs(key)

"""
import collections

def accountsMerge(accounts: list[list[str]]) -> list[list[str]]:
        
        adjList = collections.defaultdict(list)
        email_name_map = collections.defaultdict()
        visit = set()
        merged_accounts = []

        for account in accounts:
            adjList[account[1]]
            
            for i in range(2, len(account)):
                adjList[account[1]].append(account[i])
                adjList[account[i]].append(account[1])
            
            for i in range(1, len(account)):
                email_name_map[account[i]] = account[0]

        def dfs(email):
            visit.add(email)
            merged_email_list.append(email)

            for nei in adjList[email]:
                 if nei not in visit:
                      dfs(nei)


        for email in adjList.keys():
            if email not in visit:
                temp = []
                merged_email_list = []
                dfs(email)
                temp.append(email_name_map[merged_email_list[0]])
                temp += merged_email_list
                merged_accounts.append(temp)

        return merged_accounts


print(accountsMerge(accounts = [
    ["neet","neet@gmail.com","neet_dsa@gmail.com"],
    ["alice","alice@gmail.com"],
    ["neet","bob@gmail.com","neet@gmail.com"],
    ["neet","neetcode@gmail.com"]
]))