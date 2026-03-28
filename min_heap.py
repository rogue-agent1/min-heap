#!/usr/bin/env python3
"""min_heap - Binary min-heap with decrease-key."""
import sys
class MinHeap:
    def __init__(s):s.data=[];s.pos={}
    def _swap(s,i,j):s.pos[s.data[i][1]]=j;s.pos[s.data[j][1]]=i;s.data[i],s.data[j]=s.data[j],s.data[i]
    def _up(s,i):
        while i>0:
            p=(i-1)//2
            if s.data[i][0]<s.data[p][0]:s._swap(i,p);i=p
            else:break
    def _down(s,i):
        n=len(s.data)
        while True:
            sm=i;l=2*i+1;r=2*i+2
            if l<n and s.data[l][0]<s.data[sm][0]:sm=l
            if r<n and s.data[r][0]<s.data[sm][0]:sm=r
            if sm!=i:s._swap(i,sm);i=sm
            else:break
    def push(s,key,val):s.data.append((key,val));s.pos[val]=len(s.data)-1;s._up(len(s.data)-1)
    def pop(s):
        if not s.data:return None
        s._swap(0,len(s.data)-1);item=s.data.pop();del s.pos[item[1]];
        if s.data:s._down(0)
        return item
    def decrease_key(s,val,new_key):
        i=s.pos[val];s.data[i]=(new_key,val);s._up(i)
    def __len__(s):return len(s.data)
    def __bool__(s):return bool(s.data)
if __name__=="__main__":
    h=MinHeap();items=[(5,"e"),(3,"c"),(8,"h"),(1,"a"),(4,"d"),(7,"g")]
    for k,v in items:h.push(k,v)
    print("Heap extract order:")
    while h:k,v=h.pop();print(f"  {v}: {k}")
