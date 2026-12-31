class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return next(x for x in edges[0] if x in edges[1])
        