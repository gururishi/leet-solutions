class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        words = set(wordDict)
        memo = {}
        def build(start):
            if start == len(s):
                return [""]
            if start in memo:
                return memo[start]
            sentences = []
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in words:
                    for rest in build(end):
                        sentences.append(word + (" " + rest if rest else ""))
            memo[start] = sentences
            return sentences
        return build(0)