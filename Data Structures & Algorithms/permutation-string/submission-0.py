from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        n, m = len(s1), len(s2)
        if m < n:
            return False
        
        reference_dct = Counter(s1)
        window = Counter(s2[:n])

        for i in range(m - n + 1):
            if reference_dct == window:
                return True
            if i < m - n: #For handeling an edge case when window is at the end. 
                window[s2[i]] -= 1
                window[s2[i+n]] += 1
        return False