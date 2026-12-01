'''
We need to find the 3 most frequent IDs, aka top K elements
Then, multiply the result of the IDs

My approach thought is the following:
Count all of the IDs with a Dict/Counter
Do a top K heap to determine the top 3
'''

from collections import Counter
import sys
import heapq


def main():
    ids = []
    for line in sys.stdin:
        ids.append(line.strip("\n"))
    
    count = Counter(ids)
    # print(count)
    
    heap = []
    
    for id, num in count.items():
        if len(heap) < 3:
            heapq.heappush(heap, (num, id))
            # print(f" first 3 {(id, num)}")
        
        elif num > heap[0][0]:
            discard = heapq.heappushpop(heap, (num, id))
            # print(f"{(id, num)} replacing {discard}")
            # print(heap)
    
    # print(heap)
    total = 1
    for tup in heap:
        # print(tup)
        total *= int(tup[1])
    
    print(total)
    return total

def main2():
    ids = []
    for line in sys.stdin:
        ids.append(line.strip("\n"))
    
    count = Counter(ids)
    # print(count)
    
    heap = []
    
    for id, num in count.items():
        heapq.heappush(heap, (num, id)) 
    
    # print(heap)
    total = 1
    amt = 3
    for n in range(3):
        if len(heap) == 0:
            break
        num, id = heapq.heappop(heap)
        print(num)
        total *= int(id)
    
    print(total)
    return total

if __name__ == "__main__":
    # main()
    main2()
