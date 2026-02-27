class TrieNode:
    def __init__(self):
        self.children=[None]*26
        self.isEndWord=False
class Trie:
    def __init__(self):
        self.root=TrieNode()
    def insert(self,key):
        curr=self.root
        for c in key:
            idx=ord(c)-ord('a')
            if curr.children[idx] is None:
                curr.children[idx]=TrieNode()
                curr=curr.children[idx]
        curr.isEndWord=True
    def search(self,key):
        curr=self.root
        for c in key:
            idx=ord(c)-ord('a')
            if curr.children[idx] is None:
                return False
            curr=curr.children[idx]
        return curr.isEndWord
    def prefix(self,key):
        curr=self.root
        for c in key:
            idx=ord(c)-ord('a')
            if curr.children[idx] is None:
                return False
            curr=curr.children[idx]
        return True
cls=Trie()
arr=['and','ant','do','dad']
for s in arr:
    cls.insert(s)
searchkeys=['do','gee','bat']
for s in searchkeys:
    if cls.search(s):
        print(True)
    else:
        print(False)
print("End")

prefixkeys=['ge','ba','do','de']
for s in prefixkeys:
    if cls.prefix(s):
        print(True)
    else:
        print(False)
                
        
