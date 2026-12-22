class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        output = []
        map = defaultdict(list)

        for word in strs:
            count = Counter(word)
            # print(f"word is {word}")
            # print(f"count is {count}")

            #   key: value
            # count: word
            key = frozenset(count.items())
            # print(f"key is {key}")
            map[key].append(word)
            print()

        # print(map)
        # print()

        result = list(map.values())
        # print(f"result is {result}")
        return result