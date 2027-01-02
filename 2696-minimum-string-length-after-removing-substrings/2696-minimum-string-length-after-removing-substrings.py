class Solution:
    def minLength(self, s: str) -> int:
        stack=[]
        for i in s:
            if len(stack)==0:
                stack.append(i)
            else:
                element=stack[-1]
                if element=="A":
                    if i=="B":
                        stack.pop()
                    else:
                        stack.append(i)
                elif element=="C":
                    if i=="D":
                        stack.pop()
                    else:
                        stack.append(i)
                else:
                    stack.append(i)
        return len(stack)