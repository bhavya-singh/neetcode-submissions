class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # dict to store the freq maps {num: [i,j,...]}
        seen = {}

        for idx, num in enumerate(nums):
            
            if target-num in seen:
                return [seen[target-num][0], idx]
            
            # if it already exists, append the list value
            if num in seen:
                seen[num].append(idx)

            # if it doesn't exist, add to the dict
            else:
                seen[num] = [idx]
