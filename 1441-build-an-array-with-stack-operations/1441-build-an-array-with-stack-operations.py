class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        stack=[]
        result=[]
        for i in range(1,n+1):
            stack.append(i)
            result.append("Push")
            if i not in target:
                stack.pop()
                result.append("Pop")
            if stack==target:
                return result
        


