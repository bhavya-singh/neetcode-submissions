class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        # iterate and create the map of each num {num: [list of index]}
        # [3,4,5,3] => {3: [0,3], 4:[1], 5: [2]}
        for idx, num in enumerate(nums):
            if target - num in seen:
                return [seen[target - num][0], idx]
            
            if num not in seen:
                seen[num] = [idx] 
            else:
                seen[num].append(idx)