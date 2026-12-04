class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        a=n
        i=0
        while i<=a:
            if s[i]==s[n-i-1]:
                return i
            i+=1
            a-=1
        return -1
        