class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n=len(nums)
        expected_sum = (n*(n+1))//2
        current_sum = sum(nums)
        set_sum = sum(set(nums))

        repeat = current_sum - set_sum
        missing = expected_sum - set_sum
        return [repeat,missing]