class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = {}

        for s in strs:
            key = ''.join(sorted(s))
            #sorted returns a list of characters not the entire string.
            #''.join joins the characters together with nothing in between

            if key not in groups:
                groups[key] = []

                # null check and prevention
            
            groups[key].append(s)
        return list(groups.values())