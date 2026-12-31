class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        arr=[]
        for a,b in edges:
            arr.append(a)
            arr.append(b)
        dicts={}
        for i in arr:
            if i in dicts:
                dicts[i]+=1
            else:
                dicts[i]=1
        v=len(edges)
        for key,value in dicts.items():
            if value==v:
                return key
        return -1
        

            

            