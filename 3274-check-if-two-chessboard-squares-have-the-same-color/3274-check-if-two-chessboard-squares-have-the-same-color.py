class Solution:
    def checkTwoChessboards(self, c1: str, c2: str) -> bool:
        lst=[c1,c2]
        result=[(ord(i[0])%2==ord(i[1])%2)for i in lst]
        return result[0]==result[1]