class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        suma_activa = suma_maxima = nums[0]

        for num in nums[1:]:
            suma_activa = max(num, suma_activa + num)
            suma_maxima = max(suma_maxima, suma_activa)

        return suma_maxima