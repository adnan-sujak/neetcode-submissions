from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # when you access a key that doesnt exist, its default value will be 0 because int() returns 0
        freq = defaultdict(int)

        for num in nums:
            freq[num] = freq.get(num, 0) +1
    
        return sorted(freq, key=freq.get, reverse=True)[:k]
        # sort the keys by their frequency in descending order and return the first k elements

        # sorted -> freq - sorts the keys
        # key = freq.get - sorts based on their values (frequencies) instead of the numbers
        # reverse = True - sort from highest to lowest
        # [:k] - takes the first K elements

        #dictinoary becomes {1:3, 2:2, 3:1} splice the dictionary from the start to K (most freq)