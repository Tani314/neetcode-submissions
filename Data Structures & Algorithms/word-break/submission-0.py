class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words= set(wordDict)
        lengths= {len(w) for w in words}
        can_end= [False]*(len(s)+1)
        can_end[0]=True
        for end in range(1,len(s)+1):
            for length in lengths:
                start= end-length
                if start>=0 and can_end[start] and s[start:end] in words:
                    can_end[end]= True
                    break
        return can_end[len(s)]