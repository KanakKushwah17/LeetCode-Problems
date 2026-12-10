class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        count = {}
        result = []

        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        for key, value in count.items():
            if value > len(nums) // 3:
                result.append(key)

        return result