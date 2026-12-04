class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result: List[List[int]] = []

        for i in range(len(nums) - 1):
            left, right = i + 1, len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0 :
                    sub_arr = [nums[i], nums[left], nums[right]]
                    if sub_arr not in result:
                        result.append(sub_arr)

                if total < 0:
                    left += 1
                else:
                    right -= 1

        return result
           
            
        
        