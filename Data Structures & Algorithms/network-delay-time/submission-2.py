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
        paths = [(float('inf'), node) for node in range(1,n+1)]
        heapq.heapify(paths)
        heapq.heappush(paths, (0, k))
        bests = [0]+([float('inf')]*n)
        bests[k] = 0

        # print(paths)
        # dijkstras:
        # To visit:
        # NEED a maintained sorted stack! NO!

        # for node, dests in graph.items():
        toGo = k
        # print(graph)
        while toGo:
            # print(toGo)
            unvisited.remove(toGo)
            # print(paths, unvisited)
            if toGo in graph:
                # print("good")
                for targ, time in graph[toGo]:
                    # Update shortest path as we go?
                    if targ not in unvisited:
                        continue
                    # print("UPDATEING")
                    heapq.heappush(paths, (bests[toGo]+time, targ))
                    bests[targ] = min(bests[targ], bests[toGo]+time)
            
            while paths and paths[0][1] not in unvisited:
                heapq.heappop(paths)
            
            if paths and paths[0][0] != float('inf'):
                toGo = heapq.heappop(paths)[1]

            else:
                toGo = None
            
            
        if unvisited:
            return -1
        # print(unvisited, bests)
        return max(bests)
        

        # WHAT WE WANT: LONGEST, SHORTEST PATH TO ANY NODE FROM K!

        # dijkstras:

        # visit a node
        # for all nodes it points to, update dists.
        # REPEAT FOR NEXT LOWEST DIST NODE!
        
        