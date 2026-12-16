class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        strs.sort(key=lambda x: len(x))
        prefix = ""

        for idx, char in enumerate(strs[0]):
            for string in strs:
                if string[idx] != char:
                    return prefix
            prefix += char        
        
        return prefix