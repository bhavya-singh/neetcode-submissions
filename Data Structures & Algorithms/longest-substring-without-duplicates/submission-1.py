class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        maxlen = 0
        left = 0

        for right, char in enumerate(s):
            
            # if we encounter a character that's already in seen,
            # we remove the characters before and upto the previous occurence
            # and increment left to the character right after it
            while char in seen:
                seen.remove(s[left])
                left += 1

            # if it's a new character, add to seen  
            seen.add(char)

            # if current window's length is > maxlen, update maxlen
            if right-left+1 > maxlen:
                maxlen = right-left+1

        return maxlen