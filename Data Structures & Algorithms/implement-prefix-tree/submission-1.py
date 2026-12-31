class Node():
    def __init__(self, val="root"):
        self.val = val
        self.isEnd = False
        self.children = {}

class PrefixTree:
    def __init__(self):
        self.root = Node()        
    
    def _insertHelper(self, root, word: str, idx: int):
        if idx >= len(word):
            root.isEnd = True
        else:
            if word[idx] in root.children:
                self._insertHelper(root.children[word[idx]], word, idx + 1)
                return
            
            # no match, make new node
            newNode = Node(word[idx])
            root.children[word[idx]] = newNode
            self._insertHelper(newNode, word, idx + 1)

    def insert(self, word: str) -> None:
        self._insertHelper(self.root, word, 0)

    def _searchHelper(self, root, word: str, idx: int):
        if idx >= len(word):
            return root.isEnd
        else:
            if word[idx] in root.children:
                return self._searchHelper(root.children[word[idx]], word, idx + 1)
            
            return False

    def search(self, word: str) -> bool:
        return self._searchHelper(self.root, word, 0)    

    def _startsWithHelper(self, root, word: str, idx: int):
        if idx >= len(word):
            return True
        else:
            if word[idx] in root.children:
                return self._startsWithHelper(root.children[word[idx]], word, idx + 1)
            
            return False    

    def startsWith(self, prefix: str) -> bool:
        return self._startsWithHelper(self.root, prefix, 0) 
        
        