class Node:
    def __init__(self) -> None:
        self.is_word = False
        self.children: dict[str, object] = {}

class Trie:
    def __init__(self) -> None:
        self.root = Node()
    
    def insert(self, word: str):
        current = self.root
        for c in word:
            if c not in current.children:
                current.children[c] = Node()
            current = current.children[c]
        current.is_word = True


class Solution:
    def addBoldTag(self, s: str, words: List[str]) -> str:
        is_bolded = [False] * len(s)

        trie = Trie()

        for word in words:
            trie.insert(word)

        # lets find the longest matching for each starting index
        for starting_index in range(len(s)):
            max_matching_index = -1
            current = trie.root

            for i in range(starting_index, len(s)):
                if s[i] in current.children:
                    current = current.children[s[i]]
                    if current.is_word:
                        max_matching_index = i
                else:
                    break
            
            for i in range(starting_index, max_matching_index+1):
                is_bolded[i] = True
        
        # now lets enclose groups of true's into the bold ones
        result = []
        bolded = []

        for i in range(len(s)):
            if is_bolded[i]:
                bolded.append(s[i])
            else:
                if bolded:
                    result.append(f"<b>{"".join(bolded)}</b>")
                    bolded.clear()
                result.append(s[i])
        if bolded:
            result.append(f"<b>{"".join(bolded)}</b>")
        
        return "".join(result)



                    