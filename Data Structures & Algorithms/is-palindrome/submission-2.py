class Solution:
    def isPalindrome(self, s: str) -> bool:
        #list comprehension - loop through initial string, check if its alphanumerical,
        #then we continue with the expression which is converting the letters of
        #the string to lowercase
        forward = [c.lower() for c in s if c.isalnum()]
        return forward == list(reversed(forward))

        #check equality between the forward list and the new reversed list
        #returns true if its exactly the same
