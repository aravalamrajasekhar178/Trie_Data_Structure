class TrieNode:
    def __init__(self):
        self.children=[None]*26
        self.flag=False
class Trie:
    def __init__(self):
        self.root=TrieNode()
    def insert_words(self,s):
        curr=self.root
        for i in s:
            idx=ord(i)-ord('a')
            if curr.children[idx] is None:
                curr.children[idx]=TrieNode()
            curr=curr.children[idx]
        curr.flag=True
    def isCompleteString(self,s):
        curr=self.root
        for i in s:
            idx=ord(i)-ord('a')
            if curr.children[idx] is None:
                return False
            curr=curr.children[idx]
            if curr.flag==False:
                return False
        return curr.flag

words1=['n','ni','nin','ninj','ninja','ninga']
words2=['ab','bc']
def find_longest_prefix_string(words):
    cls=Trie()
    for i in words:
        cls.insert_words(i)
    res=''
    for i in words:
        if cls.isCompleteString(i):
            if res=='':
                res=i
            elif len(res)<len(i):
                res=i
            elif len(res)==len(i) and res>i:
                res=i
    return res if res else 'None'
print(find_longest_prefix_string(words1))
print(find_longest_prefix_string(words2))
words3=['cat','car','cow','c','ca','t','r','w']
print(find_longest_prefix_string(words3))

        

                
            
