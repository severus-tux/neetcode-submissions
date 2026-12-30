class Solution:
    def isValid(self, s: str) -> bool:
        stk: list[str] = []
        pairs = {'}':'{', ')':'(', ']':'['}
        for c in s:
            if c in pairs.values():
                stk.append(c)
            elif not stk or stk[-1] != pairs[c]:
                return False
            else:
                stk.pop()
        return not stk            