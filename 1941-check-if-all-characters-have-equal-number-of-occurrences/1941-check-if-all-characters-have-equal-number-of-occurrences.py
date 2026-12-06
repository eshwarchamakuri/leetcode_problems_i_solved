class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        dicts={}
        for i in s:
            if i in dicts:
                dicts[i]+=1
            else:
                dicts[i]=1
        lst=list(dicts.values())
        return len(set(lst))==1
        