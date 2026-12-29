#question:

#You are given a Directed Acyclic Graph (DAG) with n nodes labeled from 0 to n - 1, represented by a 2D array edges, where edges[i] = [ui, vi] indicates a directed edge from node ui to vi. 
#Each node has an associated score given in an array score, where score[i] represents the score of node i.
#You must process the nodes in a valid topological order. Each node is assigned a 1-based position in the processing order.
#The profit is calculated by summing up the product of each node's score and its position in the ordering.Return the maximum possible profit achievable with an optimal topological order.
#A topological order of a DAG is a linear ordering of its nodes such that for every directed edge u → v, node u comes before v in the ordering.

#SOLUTION:


Class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:

      
        need = [0] * n

        for u, v in edges:
            need[v] |= (1 << u)        
        dp = [-1] * (1 << n)
        dp[0] = 0        
        for mask in range(1 << n):

            if dp[mask] == -1:
                continue           
            pos = mask.bit_count() + 1
            for i in range(n):           
                if mask & (1 << i):
                    continue   
                if (mask & need[i]) == need[i]:

                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(dp[new_mask], profit)

        return dp[(1 << n) - 1]
