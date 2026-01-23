class Solution:
    def isPalindrome(self, s: str) -> bool:
        newStr = ""

        for c in s:
            if c.isalnum(): # checks if the character is alphanumeric
                newStr += c.lower() # converts the character to lowercase
        return newStr == newStr[::-1]    # checks if the new string is the same as the new string reversed/ [::-1] is a slice notation that reverses the string