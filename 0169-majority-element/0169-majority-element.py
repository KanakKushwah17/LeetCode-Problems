class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}
        m = 0
        result = 0
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1


            
        for key, value in count.items():
            if value > m:
                m = value
                result = key
        
        return result