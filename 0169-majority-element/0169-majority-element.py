class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        d = {}
        mx = -1

        for num in nums:
            d[num] = d.get(num,0) + 1
            mx = max(mx,d[num])

        ans = -1

        for i,j in d.items():
            if j == mx:
                ans = i

                break

        return ans