class TrieNode:
    def __init__(self):
        self.childs = {}
        self.is_end_of_word = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.childs:
                curr.childs[c] = TrieNode()
            curr = curr.childs[c]
        curr.is_end_of_word = True
        

    def search(self, word: str) -> bool:
        def dfs(curr: TrieNode,partword: str):
            result = False
            for i,c in enumerate(partword):
                if c == '.' :
                    for d in curr.childs.values():
                        result = result or dfs(d,partword[i+1:])
                        if result:
                            return True
                    if not result:
                        return False
                else:
                    if c not in curr.childs:
                        return False
                curr = curr.childs[c]
            return curr.is_end_of_word
        
        return dfs(self.root,word)
        
