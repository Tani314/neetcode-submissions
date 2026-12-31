class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        result = []
        i= 0
        while i < len(s):
            sep= s.index('#',i)
            length = int(s[i:sep])
            start= sep+1
            result.append(s[start:start+length])
            i = start+length
        return result

