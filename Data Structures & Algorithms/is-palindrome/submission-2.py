from collections import deque, defaultdict, Counter
import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_text = re.sub(r'[^a-zA-Z0-9]', '', s.lower())
        clean_text_copy=clean_text[::-1]
        if clean_text_copy==clean_text:
            return True
        else:
            return False