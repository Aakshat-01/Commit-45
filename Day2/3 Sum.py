# Given an integer array nums. Return all triplets such that:
# i != j, i != k, and j != k
# nums[i] + nums[j] + nums[k] == 0.
# Notice that the solution set must not contain duplicate triplets. One element can be a part of multiple triplets. The output and the triplets can be returned in any order.
# Example 1:
# Input: nums = [2, -2, 0, 3, -3, 5]
# Output: [[-2, 0, 2], [-3, -2, 5], [-3, 0, 3]]
# Explanation:
# nums[1] + nums[2] + nums[0] = 0
# nums[4] + nums[1] + nums[5] = 0
# nums[4] + nums[2] + nums[3] = 0
# Example 2:
# Input: nums = [2, -1, -1, 3, -1]
# Output: [[-1, -1, 2]]
# Explanation:
# nums[1] + nums[2] + nums[0] = 0
# Note that we have used two -1s as they are separate elements with different indexes
# But we have not used the -1 at index 4 as that would create a duplicate triplet



class Solution:
    def threeSum(self, nums: list) -> list[list]:
        ans=[]
        n=len(nums)
        nums.sort()
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]: continue
            j=i+1
            k=n-1
            while j<k:
                tot=nums[i]+nums[j]+nums[k]
                if tot<0:
                    j+=1
                elif tot>0:
                    k-=1
                else:
                    ans.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                    while j<k and nums[j]==nums[j-1]: j+=1
                    while j<k and nums[k]==nums[k+1]: k-=1
                    
        return ans