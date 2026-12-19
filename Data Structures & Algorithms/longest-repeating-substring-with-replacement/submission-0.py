class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        longest = 0

        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1
            #if the right pointer actually exists in the hashmap, return it and add 1

            while (right - left + 1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1
                #while the difference of the length of the substring and the greatest value in the hashmap is >k
            
            longest = max(longest, right - left + 1)
        return longest