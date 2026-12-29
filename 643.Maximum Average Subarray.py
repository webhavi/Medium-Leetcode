class Solution:
  def findMaxAverage(self,nums: list[int], k:int) - > float:

    window_sum = sum(nums[0:k])
    max_window = window_sum 

    for i in range(k,len(nums)):
      window_sum += nums[i]
      window_sum -= nums[i-k]

       max_window = max(max_window,window_sum)

    return max_window/k
