class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t:
            return ""
        need = Counter(t)
        have = defaultdict(int)
        missing = len(need)
        left =0
        best_len, best_start = float("inf"), 0
        for right , ch in enumerate(s):
            if ch in need:
                have[ch] += 1
                if have[ch] == need[ch]:
                    missing -= 1
            while missing==0:
                if right-left+1<best_len :
                    best_len,best_start= right-left+1 , left
                out = s[left]
                if out in need:
                    have[out] -= 1
                    if have[out]<need[out]:
                        missing += 1
                left+=1

        return "" if best_len==float("inf") else s[best_start:best_start+best_len]
            
            