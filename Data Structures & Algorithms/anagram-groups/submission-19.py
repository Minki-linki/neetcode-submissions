class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        box = collections.defaultdict(list)
        for word in strs:
            tuple_word = [0] * 26
            for alf in word:
                tuple_word[ord(alf) - ord('a')] += 1
            tuple_word = tuple(tuple_word)
            box[tuple_word].append(word)
        return list(box.values())