class Solution:
    def secondHighest(self, s: str) -> int:
        lst=[]
        for i in s:
            if i.isdigit():
                lst.append(int(i))
        lst=sorted(list(set(lst)))
        print(len(lst))
        if len(lst)<=1:
            return -1
        else:
            return lst[-2]
                