class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res=[]
        temp=[]
        def dfs(start):
            if len(temp)==k:
                res.append(temp.copy())
                return 
            for i in range(start,n+1):
                temp.append(i)
                dfs(i+1)
                temp.pop()

        dfs(1)
        return res


# Input: n = 3, k = 2

# Output: [
#     [1,2],
#     [1,3],
#     [2,3]
# ]