class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        calculate_set = {}
        import math
        for string in strs:
            sums = 0
            for i in string:
                sums+= ord(i) ** 2
            if sums not in calculate_set:
                calculate_set[sums] = [string]
            else:
                calculate_set[sums].append(string)
        
        keys_list = list(calculate_set.values())

        return keys_list

        