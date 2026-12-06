import json
class Solution:

    def encode(self, strs: List[str]) -> str:
        res = json.dumps(strs)
        print(res) # converts to a json formatted string 

        #input = ["hello", "world"]
        #out = '["hello", "world"]'
        return res


    def decode(self, s: str) -> List[str]:
        res = json.loads(s) # decoding takes a formatted string and reconstructs the original object
        return res
