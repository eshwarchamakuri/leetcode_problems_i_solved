class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        hash_table=[-1]*26
        total=0
        for i in range(n):
            character_position=ord(s[i])-ord("a")
            prev=hash_table[character_position]
            total+=(i-prev)*(n-i)
            hash_table[character_position]=i
        return total