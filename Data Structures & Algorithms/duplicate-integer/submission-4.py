class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() # seen so far tracker
        
        for num in nums: # go through each number at a time
            if num is seen: # 0 1 check: have we seen this number before?
                return True

            seen.add(num) # no then remember this number for next time

        return False # made it through the whole array without duplicates