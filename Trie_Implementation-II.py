class TrieNode:
    def __init__(self):
        self.children={}
        self.end=0
        self.count=0
class Trie:
    def __init__(self):
        self.root=TrieNode()
    def insert(self,word):
        curr=self.root
        for c in word:
            if c not in curr.children:
                curr.children[c]=TrieNode()
            curr=curr.children[c]
            curr.count+=1
        curr.end+=1
    def count_word_equal_to(self,word):
        curr=self.root
        for c in word:
            if c not in curr.children:
                return 0
            curr=curr.children[c]
        return curr.end
    def count_prefix_equal_to(self,pref):
        curr=self.root
        for c in pref:
            if c not in curr.children:
                return 0
            curr=curr.children[c]
        return curr.count
    def erase(self,word):
        stack=[]
        curr=self.root
        for c in word:
            if c not in curr.children:
                return
            stack.append((curr,c))
            curr=curr.children[c]
            curr.count-=1
        curr.end-=1
        for node,c in stack:
            if node.children[c].count==0:
                node.children.pop(c)
cls=Trie()
cls.insert("apple")
print(cls.count_word_equal_to("apple"))
cls.insert("app")
print(cls.count_prefix_equal_to("app"))
cls.erase("apple")
print(cls.count_prefix_equal_to("app"))
cls.erase("app")
cls.insert("apparatus")
print(cls.count_prefix_equal_to("app"))
print(cls.count_word_equal_to("apparatus"))


