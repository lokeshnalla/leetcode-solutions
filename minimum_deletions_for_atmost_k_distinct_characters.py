from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Count frequency of each character
        freq = list(Counter(s).values())
        
        # If distinct characters are already <= k, no deletions needed
        if len(freq) <= k:
            return 0
        
        # Sort frequencies in ascending order
        freq.sort()
        
        # Delete the least frequent characters until only k remain
        deletions_needed = len(freq) - k
        return sum(freq[:deletions_needed])