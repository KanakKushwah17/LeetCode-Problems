class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        store=[]
        for i in nums1:
            for j in nums2:
                if i==j:
                    if i not in store:
                        store.append(i)
        return store