class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
       ones,max_ones=0,0
       for i in nums:
         if i==1:
            ones+=1
            max_ones=max(max_ones,ones)
         else:
            ones=0
       return max_ones
        
