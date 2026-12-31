class Solution:
    def lengthOfLongestSubstring(self, string: str) -> int:
        arr=[]
        s=""
        for i in string:
            if i not in s:
                s+=i
            else:
                arr.append(len(s))
                s=s[s.index(i)+1:]+i
        arr.append(len(s))
        return max(arr)
                