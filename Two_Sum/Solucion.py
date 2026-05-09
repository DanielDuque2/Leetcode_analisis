class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        dictSoporte = {}

        for i, num in enumerate(nums):
            complemento = target - num
            if complemento in dictSoporte:
                return [dictSoporte[complemento], i]
            dictSoporte[num] = i

        return []