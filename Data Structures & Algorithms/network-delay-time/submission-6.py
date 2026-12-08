import bisect
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Check for discons? maybe...

        # create graph:
        graph = {}
        for source, targ, time in times:
            if source in graph:
                graph[source].append((targ, time))
            else:
                graph[source] = [(targ,time)]
        
        # getting unvisited (val is current shortest path)
        # paths = [0]+[float('inf')]*n
        # paths[k] = 0
        unvisited = set(range(1,n+1))
        paths = [(0,k)]
        heapq.heapify(paths)
        bests = [0]+([float('inf')]*n)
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
                    if targ not in unvisited:
                        continue

                    newDist = bests[node]+time
                    if newDist < bests[targ]:
                        heapq.heappush(paths, (newDist, targ))
                        bests[targ] = newDist

            
        return -1

        
        