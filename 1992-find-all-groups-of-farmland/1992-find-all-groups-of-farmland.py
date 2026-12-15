class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows = len(land)
        cols = len(land[0])
        result = []

        for r in range(rows):
            for c in range(cols):

                if land[r][c] == 1:

                    right = c 

                    while right + 1 < cols and land[r][right + 1] == 1:
                        right += 1

                    bottom = r

                    while bottom  + 1 <rows and land[bottom + 1][c] == 1:
                        bottom += 1
                    
                    for i in range(r, bottom + 1):
                        for j in range(c, right+1):
                            land[i][j] = 0

                    result.append([r,c, bottom, right])
                    
        return result