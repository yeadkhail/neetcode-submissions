class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        res = ""
        for str1 in strs:
            n = len(str1)
            res += str(n)
            res+= '#'
            res+= str1

        return res

    def decode(self, s: str) -> List[str]:
        if len(s) == 0:
            return []
        res = []

        i,j = 0,0

        while i< len(s):
            while s[j]!= '#':
                j+=1 
            n = int(s[i:j])
            i = j+1
            j = i+n
            res.append(s[i:j])
            i = j
        return res


