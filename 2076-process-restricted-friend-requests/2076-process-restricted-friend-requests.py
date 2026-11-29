class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        
        parent = list(range(n))

        def find (x: int ) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]    
            return x

        ans : list[bool] = []

        for u,v in requests:
            ru,rv = find(u), find(v)

            if ru == rv:
                ans.append(True)
                continue
            allowed = True

            for x, y in restrictions:
                rx,ry = find(x) , find(y)

                if (rx == ru and ry == rv) or (rx == rv and ry ==ru):
                    allowed = False
                    break
            if allowed:
                parent[rv] = ru
                ans.append(True)
            else:
                ans.append(False)
        return ans
