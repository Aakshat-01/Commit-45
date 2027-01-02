# Given an array nums consisting of only 0, 1, or 2. Sort the array in non-decreasing order.
# The sorting must be done in-place, without making a copy of the original array.
# Example 1:
# Input: nums = [1, 0, 2, 1, 0]
# Output: [0, 0, 1, 1, 2]
# Explanation:
# The nums array in sorted order has 2 zeroes, 2 ones and 1 two
# Example 2:
# Input: nums = [0, 0, 1, 1, 1]
# Output: [0, 0, 1, 1, 1]
# Explanation:
# The nums array in sorted order has 2 zeroes, 3 ones and zero twos



class Solution:
    def sortZeroOneTwo(self, arr):
        n=len(arr)
        l,m,h=0,0,n-1
        while(m<=h):
            if arr[m]==0:
                arr[l],arr[m]=arr[m],arr[l]
                l+=1
                m+=1
            elif arr[m]==1:
                m+=1
            else:
                arr[m],arr[h]=arr[h],arr[m]
                h-=1
        return arr
