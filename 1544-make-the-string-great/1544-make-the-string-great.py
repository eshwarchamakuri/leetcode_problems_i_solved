class Solution:
    def makeGood(self, s: str) -> str:
        stack=[]
        for i in s:
            if len(stack)==0:
                stack.append(i)
            else:
                element=stack[-1]
                if element.islower() and i.isupper() or element.isupper() and i.islower():
                    if element.lower()==i.lower():
                        stack.pop()
                    else:
                        stack.append(i)
                else:
                    stack.append(i)
                
        return "".join(stack)