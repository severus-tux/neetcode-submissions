class Solution:
    def isPalindrome(self, s: str) -> bool:
        # clean_string = "".join(c for c in s if c.isalnum()).lower()
        clean_string = "".join(filter(str.isalnum, s)).lower()
        return clean_string == clean_string[::-1]