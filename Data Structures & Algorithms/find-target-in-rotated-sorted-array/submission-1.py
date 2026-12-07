class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        cache = [(float("inf"), 0)]
        while l <= r:
            middle = int((l+r)/2)

            if nums[middle] < cache[0][0]:
                cache[0] = (nums[middle], middle)
            #if right side is normal
            if nums[middle] <= nums[r]:
                r = middle - 1
                
            #if right side is not normal
            elif nums[middle] >= nums[r]:
                l = middle + 1
        
        smallestIndex = cache[0][1]
        smallestNum = cache[0][0]
        if smallestNum <= target and nums[-1] >= target:
            l = smallestIndex
            r = len(nums) - 1
        else:
            l = 0
            r = smallestIndex - 1
        print(l)
        print(r)
        while l <= r:
            middle = int((l+r)/2)
            if nums[middle] == target:
                return middle
            if target < nums[middle]:
                r = middle - 1
            else:
                l = middle + 1
        return -1
            

            


