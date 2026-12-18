class Solution:
    def firstUniqChar(self, s: str) -> int:
        dict1 = {}
        for i in s:
            if i not in dict1:
                dict1[i]=1
            else:
                dict1[i] = dict1.get(i , 0)+1
        for key , value in dict1.items():
            if value==1:
                for i in range(len(s)):
                    if s[i] ==key:
                        return(i)
                break
            
        return -1