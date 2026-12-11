class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        store=[]
        for i in matrix:
            for j in i:
                store.append(j)
        store.sort()
        return store[k-1]