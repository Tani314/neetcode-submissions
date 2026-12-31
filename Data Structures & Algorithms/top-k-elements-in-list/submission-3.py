class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        buckets= [[] for _ in range(len(nums)+1)]
        result = []
        for value,freq in counts.items():
            buckets[freq].append(value)
        
        for freq in range(len(buckets)-1,0,-1):
            for value in buckets[freq]:
                result.append(value)
                if len(result)==k:
                    return result
        
        return result



