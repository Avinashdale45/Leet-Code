from collections import defaultdict

class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        for a, b in invocations:
            graph[a].append(b)
        
        # Step 1: Find all suspicious methods starting from k
        suspicious = set()
        stack = [k]
        suspicious.add(k)
        
        while stack:
            curr = stack.pop()
            for nxt in graph[curr]:
                if nxt not in suspicious:
                    suspicious.add(nxt)
                    stack.append(nxt)
        
        # Step 2: Check if any non-suspicious method invokes a suspicious method
        for a, b in invocations:
            if a not in suspicious and b in suspicious:
                return list(range(n))
        
        # Step 3: Remove all suspicious methods
        return [i for i in range(n) if i not in suspicious]