class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.rstrip()
        a=1
        x=s[-a]
        if " " not in s:
            return len(s)
        count=0
        while x!=" ":
            x=s[-a]
            count+=1
            a+=1
            # print(s[-a])
        return count-1