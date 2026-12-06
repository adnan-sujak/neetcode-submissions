class Solution:

    def encode(self, strs: List[str]) -> str:
        #["Hello", "World"]
        result = ""

        for word in strs:
            result +=str(len(word)) + "#" + word
            #        5#Hello5#World
        
        return result


    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i # reassign the pointer

            while s[j] != "#": #while we are still traversing a word
                j += 1 #passed a word
            
            length = int(s[i:j]) # length of a word
            word = s[j+1: j+1+length] #j+1 to skip the len at start? then cut out the rest of the word

            result.append(word)
            i = j + 1 + length # j + 1 to skip the number at start, then add the length of the word
            # on top of that to go on to the next word
        return result

