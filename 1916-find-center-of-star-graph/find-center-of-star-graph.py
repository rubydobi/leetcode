class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        a=0
        if (edges[0][0]==edges[1][0]):
            a=edges[0][0]
        elif (edges[0][0]==edges[1][1]):
            a=edges[0][0]
        elif (edges[0][1]==edges[1][0]):
            a=edges[0][1]
        else:
            a=edges[0][1]
        return a