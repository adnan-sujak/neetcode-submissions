class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2 # middle of array, always recalculating the midpoint meaning we dont have
            # to manually move the pointers

            if nums[mid] > nums[right]: # if an anomaly occurs on the right side of the array
                left = mid + 1 # we know that we need to search right, so set left pointer ahead of mid
            else:
                right = mid # no anomaly on the right side, set the right pointer at mid and continue the search.
        return nums[left]

        # we can return left or right, the loop terminates
        # because left < right is now false, both pointers
        # are at a single value and we could also return nums[right]