class Solution:
    def containsNearbyDuplicate(self, nums, k):

      frequancy = {}
      for i in range(len(nums)):
        if nums[i] in frequancy:
          if i - frequancy[nums[i]] <= k:
            return True

        frequancy[nums[i]] = i
      return False
