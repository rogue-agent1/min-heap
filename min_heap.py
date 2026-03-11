#!/usr/bin/env python3
"""min_heap — Binary min-heap from scratch (no heapq). Zero deps."""

class MinHeap:
    def __init__(self):
        self.data = []

    def push(self, val):
        self.data.append(val)
        self._sift_up(len(self.data) - 1)

    def pop(self):
        if not self.data:
            raise IndexError("empty heap")
        self.data[0], self.data[-1] = self.data[-1], self.data[0]
        val = self.data.pop()
        if self.data:
            self._sift_down(0)
        return val

    def peek(self):
        if not self.data:
            raise IndexError("empty heap")
        return self.data[0]

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if self.data[i] < self.data[parent]:
                self.data[i], self.data[parent] = self.data[parent], self.data[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        n = len(self.data)
        while True:
            smallest = i
            l, r = 2*i+1, 2*i+2
            if l < n and self.data[l] < self.data[smallest]:
                smallest = l
            if r < n and self.data[r] < self.data[smallest]:
                smallest = r
            if smallest != i:
                self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
                i = smallest
            else:
                break

    def __len__(self):
        return len(self.data)

    def __bool__(self):
        return bool(self.data)

def heapsort(arr):
    h = MinHeap()
    for x in arr:
        h.push(x)
    return [h.pop() for _ in range(len(h))]

def main():
    h = MinHeap()
    vals = [42, 15, 8, 23, 4, 16, 99, 1]
    for v in vals:
        h.push(v)
    print(f"Heap after inserting {vals}:")
    print(f"  Min: {h.peek()}, Size: {len(h)}")
    print(f"  Extract all: {[h.pop() for _ in range(len(h))]}")
    print(f"\nHeapsort [5,3,8,1,9,2]: {heapsort([5,3,8,1,9,2])}")

if __name__ == "__main__":
    main()
