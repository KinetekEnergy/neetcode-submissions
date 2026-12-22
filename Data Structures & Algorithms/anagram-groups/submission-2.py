class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        output = []
        map = defaultdict(list)

        for word in strs:
            count = Counter(word)

            #   key: value
            # count: word
            key = frozenset(count.items())
            map[key].append(word)

        result = list(map.values())
        return result