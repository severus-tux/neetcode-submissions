class Solution:
    def isValid(self, s: str) -> bool:
        stk: list[str] = []
        pairs = {'}':'{', ')':'(', ']':'['}
        for c in s:
            if c in pairs.values():
                stk.append(c)
            elif not stk or stk.pop() != pairs[c]:
                return False
        return not stk            