class Solution:
    def isValid(self, s: str) -> bool:
        closer_to_opener = {")":"(", "}":"{","]":"["}
        stack= []
        for ch in s:
            if ch in closer_to_opener:
                if not stack or stack[-1] != closer_to_opener[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        return not stack
            
        