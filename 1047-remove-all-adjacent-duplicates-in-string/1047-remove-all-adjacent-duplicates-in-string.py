class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack=[]
        for i in s:
            if len(stack)==0:
                stack.append(i)
            else:
                element1=stack[-1]
                if element1==i:
                    stack.pop()
                else:
                    stack.append(i)
        return "".join(stack)