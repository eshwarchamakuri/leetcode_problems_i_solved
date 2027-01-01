# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, x: int) -> int:
        i=1
        j=x
        while i<j:
            mid=(i+j)//2
            if isBadVersion(mid):
                j=mid
            else:
                i=mid+1
        return i