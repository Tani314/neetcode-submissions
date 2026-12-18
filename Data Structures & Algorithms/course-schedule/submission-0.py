from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        dependents =[[] for _ in range(numCourses)]
        remaining_prereqs = [0]*numCourses
        for course, prereqs in prerequisites:
            dependents[prereqs].append(course)
            remaining_prereqs[course] += 1
        queue = deque(c for c in range(numCourses) if remaining_prereqs[c] == 0)
        taken = 0

        while queue:
            course= queue.popleft()
            taken += 1
            for nxt in dependents[course]:
                remaining_prereqs[nxt] -= 1
                if(remaining_prereqs[nxt]==0):
                    queue.append(nxt)
        return taken==numCourses
