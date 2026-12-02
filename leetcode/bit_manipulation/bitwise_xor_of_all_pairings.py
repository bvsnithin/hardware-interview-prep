# https://leetcode.com/problems/bitwise-xor-of-all-pairings/?envType=problem-list-v2&envId=brainteaser

class Solution:
    def xorAllNums(self, nums1: list[int], nums2: list[int]) -> int:
        # [2,1,3] = [0010, 0001, 0011]
        # [10,2,5,0] = [1010, 0010, 0101, 0000]
        # [2^10 2^2, 2^5, 2^0, 1^10, 1^2, 1^5, 1^0, 3^10, 3^2, 3^5, 3^0]
        # Number of times occured in final array xor:
        # 2: 4+3 = 7
        # 1: 4
        # 3: 4
        # 10: 3
        # 5: 3
        # 0: 3
        # Leave out even times occuring number as they will cancel out in the xor
        # 2 ^ 10 ^ 5 ^ 0 = 0010 ^ 1010 ^ 0101 ^ 0000 = 1101

        # A number i in nums1 occurs len(nums2) times
        # A number j in nums2 occurs len(nums1) times  
        # If len(nums1) is even, we can discard all numbers in nums2 as they will cancel out each other. Similarly if nums2 length is even, we can discard all nums1 numbers. 
        
        result = 0
        if(len(nums1)%2 == 0 and len(nums2)%2 == 0):
            return 0

        elif len(nums1)%2 == 0:
            for x in nums1:
                result = result ^ x

        elif len(nums2)%2 == 0:
            for x in nums2:
                result = result ^ x

        else:
            for x in nums1:
                result = result ^ x

            for x in nums2:
                result = result ^ x

        return result