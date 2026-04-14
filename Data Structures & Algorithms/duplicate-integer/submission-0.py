class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        di={}

        for i in nums:
            if i in di:
                di[i]+=1

            else:
                di[i]=1
        for i in di:
            if di[i]>1:
                return True
            
        return False
