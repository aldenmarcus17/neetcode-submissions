class Node():
    def __init__(self, val="root"):
        self.val = val
        self.isEnd = False
        self.children = []

class PrefixTree:
    def __init__(self):
        self.root = Node()        
    
    def _insertHelper(self, root, word: str, idx: int):
        if idx >= len(word):
            root.isEnd = True
        else:
            for child in root.children:
                if child.val == word[idx]:
                    self._insertHelper(child, word, idx + 1)
                    return
            
            # no match, make new node
            newNode = Node(word[idx])
            root.children.append(newNode)
            self._insertHelper(newNode, word, idx + 1)

    def insert(self, word: str) -> None:
        self._insertHelper(self.root, word, 0)

    def _searchHelper(self, root, word: str, idx: int):
        if idx >= len(word):
            return root.isEnd
        else:
            for child in root.children:
                if child.val == word[idx]:
                    return self._searchHelper(child, word, idx + 1)
            
            return False

    def search(self, word: str) -> bool:
        return self._searchHelper(self.root, word, 0)    

    def _startsWithHelper(self, root, word: str, idx: int):
        if idx >= len(word):
            return True
        else:
            for child in root.children:
                if child.val == word[idx]:
                    return self._startsWithHelper(child, word, idx + 1)
            
            return False    

    def startsWith(self, prefix: str) -> bool:
        return self._startsWithHelper(self.root, prefix, 0) 
        
        