#!/usr/bin/env python3
"""Disjoint set (Union-Find) with path compression and union by rank."""
import sys

class DisjointSet:
    def __init__(self,n):self.parent=list(range(n));self.rank=[0]*n;self.count=n
    def find(self,x):
        while self.parent[x]!=x:self.parent[x]=self.parent[self.parent[x]];x=self.parent[x]
        return x
    def union(self,x,y):
        rx,ry=self.find(x),self.find(y)
        if rx==ry:return False
        if self.rank[rx]<self.rank[ry]:rx,ry=ry,rx
        self.parent[ry]=rx
        if self.rank[rx]==self.rank[ry]:self.rank[rx]+=1
        self.count-=1;return True
    def connected(self,x,y):return self.find(x)==self.find(y)
    def components(self):
        groups={};
        for i in range(len(self.parent)):groups.setdefault(self.find(i),[]).append(i)
        return list(groups.values())

def main():
    if len(sys.argv)>1 and sys.argv[1]=="--test":
        ds=DisjointSet(10)
        assert ds.count==10
        ds.union(0,1);ds.union(2,3);ds.union(0,2)
        assert ds.connected(0,3) and ds.connected(1,2)
        assert not ds.connected(0,5)
        assert ds.count==7
        ds.union(4,5);ds.union(6,7);ds.union(4,6)
        assert ds.count==4
        comps=ds.components()
        assert len(comps)==4
        print("All tests passed!")
    else:
        ds=DisjointSet(5)
        ds.union(0,1);ds.union(3,4)
        print(f"Components: {ds.components()}")
if __name__=="__main__":main()
