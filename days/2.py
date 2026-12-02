'''
The waypoints appear in a repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v). The robot starts at a red waypoint. So, the first few waypoints look like this:

'''

import sys
from collections import Counter

waypoints = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5
}

def part1(path: str) -> int:
    prev = 'r'
    
    total = 0
    print(path)
    for char in path:
        dist = (waypoints[char] - waypoints[prev]) % 6
        if dist == 0:
            dist = 6
        print(f"from {prev} to {char} is {dist}")
        total += dist
        prev = char
    print(total)
    return total


def part2(path: str) -> int:
    amounts = Counter(path)
    remaining = set(path)
    # print(remaining)
    total = 0
    prev = 'r'
    while remaining:
        if prev in remaining:
            total += 6 * amounts[prev]
            remaining.remove(prev)
            # print(total, remaining)
            continue
        
        best = 0
        bestchar = ''
        for char in remaining:
            dist = (waypoints[char] - waypoints[prev]) % 6
            # print(dist, char)
            if dist > best:
                best = dist
                bestchar = char
        
        total += best
        amounts[bestchar] -= 1
        if amounts[bestchar] > 0:
            total += amounts[bestchar] * 6
        remaining.remove(bestchar)
        # print(total, remaining)
        prev = bestchar
    
    print(total)
    return(total)

if __name__ == "__main__":
    path = sys.stdin.readline()
    part2(path)