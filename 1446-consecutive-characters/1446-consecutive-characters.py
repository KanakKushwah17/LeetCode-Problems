
class Solution:
    def maxPower(self, s: str) -> int:
        count = 1
        max = 1

        for i in range(len(s) - 1):
            if s[i] == s[i + 1]:
                count = count+1
            else:
                count = 1

            if count > max:
                max = count

        return max
