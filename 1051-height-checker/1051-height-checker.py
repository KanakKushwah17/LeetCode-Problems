class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        result = sorted(heights)
        count=0
        for a, b in zip(heights, result):
            if a!=b:
                count = count+1
        return count   

     

        
