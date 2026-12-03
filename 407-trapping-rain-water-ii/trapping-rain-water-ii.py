class Solution:
    def trapRainWater(self, heightMap: list[list[int]]) -> int:
        import heapq
        rows, cols = len(heightMap), len(heightMap[0])
        visited = [[False] * cols for _ in range(rows)]
        heap = []
        for r in range(rows):
            for c in (0, cols - 1):
                if not visited[r][c]:
                    visited[r][c] = True
                    heapq.heappush(heap, (heightMap[r][c], r, c))
        for c in range(cols):
            for r in (0, rows - 1):
                if not visited[r][c]:
                    visited[r][c] = True
                    heapq.heappush(heap, (heightMap[r][c], r, c))
        water = 0
        while heap:
            level, r, c = heapq.heappop(heap)
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                    visited[nr][nc] = True
                    h = heightMap[nr][nc]
                    water += max(0, level - h)
                    heapq.heappush(heap, (max(level, h), nr, nc))
        return water