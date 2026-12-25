class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights) - 1
        largest = (j - i) * min(heights[i], heights[j])

        while i < j:
            if heights[i] >= heights[j]:
                j -= 1
            else:
                i += 1
            
            largest = max(largest, (j - i) * min(heights[i], heights[j]))
        
        return largest