class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        map = {} # hashmap

        for index in range(len(nums)):
            number = nums[index]
            complement = target - number


            fetchedVal = map.get(complement, None)
            if fetchedVal != None:
                return [fetchedVal, index]

            #    key: value
            # number: index
            map[number] = index

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # map = {value: index for index, value in enumerate(nums)}

        # # value --> index

        # i = 0
        # while i <= target:
        #     v1 = map.get(i, None)
        #     v2 = map.get(target - i, None)

        #     if v1 == None or v2 == None:
        #         i += 1
        #     else:
        #         return [v1, v2]