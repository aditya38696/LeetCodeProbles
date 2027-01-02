# 1. Linear Search
# Given an array of integers nums and an integer target, find the smallest index (0 based indexing) where the target appears in the array. If the target is not found in the array, return -1
# Example 1:
# Input: nums = [2, 3, 4, 5, 3], target = 3
# Output: 1
# Explanation:
# The first occurrence of 3 in nums is at index 1 
class Solution:
    def linearSearch(self, nums, target):
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1
    
# 2.Largest Element
# Given an array of integers nums, return the value of the largest element in the array
# Example 1:
# Input: nums = [3, 3, 6, 1]
# Output: 6
# Explanation: The largest element in array is 6
class Solution:
    def largestElement(self, nums):
        lar_ele = nums[0]
        for ele in nums:
            if ele > lar_ele:
                lar_ele = ele 
        return lar_ele

"""3. Move Zeros to End
Given an array o inergers nums with  value return the aray moves zeros to end in the array
Input : nums = [0,1,0,3,2,0]
output : [1,3,4,0,0,0]
Explination : all zeros move to end"""
class Solution:
    def moveZeroes(self,nums):
        index = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[index] = nums[i]
                index += 1
        while index < len(nums):
            nums[index] = 0
            index += 1