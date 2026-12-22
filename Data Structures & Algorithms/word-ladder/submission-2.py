class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        alphabet = list("abcdefghijklmnopqrstuvwxyz")
        n = len(beginWord)
        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        # build graph by words by trying to change each letter in current word into a different letter and if in word list, we add a node and edge
        adj = defaultdict(set)
        q = deque([beginWord])
        seen = set([beginWord])
        level = 0
        while q:
            level += 1
            for _ in range(len(q)):
                curr = q.popleft()

                for i in range(n):
                    curr_list = list(curr)
                    for letter in alphabet:
                        if letter == curr[i]:
                            continue
                        curr_list[i] = letter
                        to_check = ''.join(curr_list)
                        if to_check in seen:
                            continue
                        if to_check in word_set:
                            if to_check == endWord:
                                return level + 1
                            adj[curr].add(to_check)
                            q.append(to_check)
                            seen.add(to_check)
                        curr_list[i] = curr[i]
        return 0