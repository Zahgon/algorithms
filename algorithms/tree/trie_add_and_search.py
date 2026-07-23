
import collections


class TrieNode:
    def __init__(self, letter, is_terminal=False):
        self.children = dict()
        self.letter = letter
        self.is_terminal = is_terminal


class WordDictionary:
    def __init__(self):
        self.root = TrieNode("")

    def add_word(self, word):
        pass

    def search(self, word, node=None):
        cur = node
        if not cur:
            cur = self.root
        for i, letter in enumerate(word):
            if letter == ".":
                if i == len(word) - 1:  # if last character
                    return any(
                        child.is_terminal
                        for child in cur.children.itervalues()
                    )
                return any(
                    self.search(word[i + 1 :], child)
                    for child in cur.children.itervalues()
                )
            if letter not in cur.children:
                return False
            cur = cur.children[letter]
        return cur.is_terminal


class WordDictionary2:
    def __init__(self):
        self.word_dict = collections.defaultdict(list)

    def add_word(self, word):
        pass

    def search(self, word):
        if not word:
            return False
        if "." not in word:
            return word in self.word_dict[len(word)]
        for v in self.word_dict[len(word)]:
            for i, ch in enumerate(word):
                if ch != v[i] and ch != ".":
                    break
            else:
                return True
        return False
