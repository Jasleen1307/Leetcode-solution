class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        maxArea=0
        while left<right:
            h=min(height[left],height[right])
            width=right-left
            area=h*width
            maxArea=max(maxArea,area)

            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return maxArea            

        