class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        successors = {ch : set() for word in words for ch in word}
        indegree= {ch:0 for ch in successors}

        for first, second in zip(words,words[1:]):
            for a,b in zip(first,second):
                if a!= b:
                    if b not in successors[a]:
                        successors[a].add(b)
                        indegree[b]+=1
                    break
            else:
                if len(first)>len(second):
                    return ""
        

        queue = deque(ch for ch in indegree if indegree[ch]==0)
        order = []

        while(queue):
            ch = queue.popleft()
            order.append(ch)
            for nxt in successors[ch]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)
        print(order)
        return "".join(order) if len(order)==len(successors) else ""


    