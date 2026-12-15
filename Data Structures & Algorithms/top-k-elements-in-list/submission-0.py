class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # [1,2,2,3,3,3]
        # {1: 1, 2: 2, 3: 3}

        arr_map = {}
        for num in nums:
            if num in arr_map:
                arr_map[num] += 1
            else:
                arr_map[num] = 1
        
        keys = list(arr_map.keys())
        keys.sort(key=lambda x: arr_map[x], reverse=True)
        return keys[:k]