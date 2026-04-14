class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def d(c):
            di={}
            for i in c:
                if i in di:
                    di[i]+=1 
                else:
                    di[i]=1
            return di

        return d(s)==d(t)