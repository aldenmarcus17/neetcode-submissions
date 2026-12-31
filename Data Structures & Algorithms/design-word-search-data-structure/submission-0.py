class Node():
    def __init__(self, val="root"):
        self.val = val
        self.isEnd = False
        self.children = {}

class WordDictionary:

    def __init__(self):
        self.root = Node()
    
    def _addWordHelper(self, node, word, idx):
        if idx < len(word):
            if word[idx] not in node.children:
                node.children[word[idx]] = Node(word[idx])
            self._addWordHelper(node.children[word[idx]], word, idx + 1)
        else:
            node.isEnd = True

    def addWord(self, word: str) -> None:
        self._addWordHelper(self.root, word, 0)

    def _searchHelper(self, node, word, idx):
        if idx < len(word):
            if word[idx] == '.':
                for key in node.children:
                    if self._searchHelper(node.children[key], word, idx + 1):
                        return True
                return False
            elif word[idx] in node.children:
                return self._searchHelper(node.children[word[idx]], word, idx + 1)
            else:
                return False
        elif node.isEnd:
            return True
        else:
            return False

    def search(self, word: str) -> bool:
        return self._searchHelper(self.root, word, 0)

        
