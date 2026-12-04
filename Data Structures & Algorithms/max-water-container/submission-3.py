class Solution:
    def maxArea(self, heights: List[int]) -> int:
        most_water = 0
        l, r = 0, len(heights) - 1

        while l < r:
            h =  min(heights[l], heights[r])
            most_water = max(most_water, h * (r-l))
            
            while l < r and heights[l] <= h:
                l += 1

            while l < r and heights[r] <= h:
                r -= 1

        return most_water
        