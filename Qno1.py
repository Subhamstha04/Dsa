from math import gcd
from collections import defaultdict

def max_points_on_line(points):
    if len(points) <= 1:
        return len(points)
    
    max_count = 1
    for i in range(len(points)):
        slopes = defaultdict(int)
        duplicates = 0
        local_max = 1  # At least the point itself
        
        for j in range(len(points)):
            if i == j:
                continue
            if points[i] == points[j]:
                duplicates += 1
                continue
            
            dx = points[j][0] - points[i][0]
            dy = points[j][1] - points[i][1]
            
            if dx == 0:
                slope = float('inf')  # Vertical line
            elif dy == 0:
                slope = 0  # Horizontal line
            else:
                # Reduce fraction dy/dx
                g = gcd(abs(dx), abs(dy))
                dx //= g
                dy //= g
                # Normalize sign
                if dx < 0:
                    dx = -dx
                    dy = -dy
                slope = (dy, dx)
            
            slopes[slope] += 1
            local_max = max(local_max, slopes[slope] + 1)  # +1 for origin
        
        # Add duplicates to all lines
        if slopes:
            local_max = max(local_max, max(slopes.values()) + 1 + duplicates)
        else:
            local_max += duplicates
        
        max_count = max(max_count, local_max)
    
    return max_count

# Test Example 1
print(max_points_on_line([[1,1], [2,2], [3,3]]))  # Output: 3

# Test Example 2
print(max_points_on_line([[1,1], [3,2], [5,3], [4,1], [2,3], [1,4]]))  # Output: 4