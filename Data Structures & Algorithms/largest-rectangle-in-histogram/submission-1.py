class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        res = -1
        for i, height in enumerate(heights):
            start = i
            while stack and stack[-1][0] > height:
                height_s, i_s = stack.pop()
                res = max(res, height_s * (i - i_s))
                start = i_s
            stack.append([height, start])   

        while stack:
            height_s, i_s = stack.pop()
            res = max(res, height_s * (len(heights) - i_s))
            
        return res    