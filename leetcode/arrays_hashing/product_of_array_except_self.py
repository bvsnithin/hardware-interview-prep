# https://leetcode.com/problems/product-of-array-except-self/

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # answer[i] = product up until i-1 * product after i
        #           = product until [i-1] * product from i+1 to n
        n = len(nums)
        prefixProduct = [1]*n # For an index i, this array stores the product of all the values before the index i (product until [i-1])
        suffixProduct = [1]*n # For an index i, this array stores the product of all the values after the index i (product from i+1 to n)

        for i in range(1, n):
            prefixProduct[i] = nums[i-1] * prefixProduct[i-1]
        
        for i in range(n-2, -1, -1):
            suffixProduct[i] = nums[i+1] * suffixProduct[i+1]
        
        answer = [1]*n

        for i in range (0, n):
            answer[i] = prefixProduct[i] * suffixProduct[i]

        return answer
        