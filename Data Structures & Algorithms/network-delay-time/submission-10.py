import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Check for discons? maybe...

        # create graph:
        graph = {}
        for source, targ, time in times:
            graph.setdefault(source, []).append((targ,time))
            
        
        # getting unvisited (val is current shortest path)
        unvisited = set(range(1,n+1))
        paths = [(0,k)]
        heapq.heapify(paths)
        bests = ([float('inf')]*(n+1))
        bests[k] = 0

        # print(paths)
        # dijkstras:
        # To visit:
        # NEED a maintained sorted stack! NO!

        # for node, dests in graph.items():
        # print(graph)

        while paths:
            dist, node = heapq.heappop(paths)
            if node not in unvisited:
                continue

            unvisited.remove(node)
            if not unvisited:
                return dist

            if node in graph:
                for targ, time in graph[node]:
                    newDist = dist+time

                    if newDist < bests[targ]:
                        heapq.heappush(paths, (newDist, targ))
                        bests[targ] = newDist

        return -1

        
        