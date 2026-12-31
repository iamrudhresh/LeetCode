class Solution:
    def findCenter(self, A: List[List[int]]) -> int:
        return next(x for x in A[0] if x in A[1])