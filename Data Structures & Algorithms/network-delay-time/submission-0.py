import bisect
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
        paths = [0]+[float('inf')]*n
        paths[k] = 0
        unvisited = set(range(1,n+1))
        # dijkstras:
        # To visit:
        # NEED a maintained sorted stack! NO!

        # for node, dests in graph.items():
        toGo = k
        print(graph)
        while toGo:
            print(toGo)
            unvisited.remove(toGo)
            print(paths, unvisited)
            if toGo in graph:
                print("good")
                for targ, time in graph[toGo]:
                    # Update shortest path as we go?
                    if targ not in unvisited:
                        continue
                    print("UPDATEING")
                    paths[targ] = min(paths[targ], paths[toGo]+time)
            
            toGo = None
            smol = float('inf')
            for node in unvisited:
                if paths[node] < smol:
                    smol = paths[node]
                    toGo = node
            

        if unvisited:
            return -1
        return max(paths)
        

        # WHAT WE WANT: LONGEST, SHORTEST PATH TO ANY NODE FROM K!

        # dijkstras:

        # visit a node
        # for all nodes it points to, update dists.
        # REPEAT FOR NEXT LOWEST DIST NODE!
        
        