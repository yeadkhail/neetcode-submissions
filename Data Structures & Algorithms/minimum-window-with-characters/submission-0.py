class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if (len(s) < len(t)):
            return ""

        len_s = len(s)
        len_t = len(t)

        count = 0
        dic_t = {chr(ord('A')+i): 0 for i in range(122-64)}
        dic_s = {chr(ord('A')+i): 0 for i in range(122-64)}
        for i in range(len_t):
            dic_t[t[i]] += 1

        required = sum(1 for c in dic_t if dic_t[c] > 0)
        j = 0
        pair = (1001,"")
        for i in range(len_s):
            dic_s[s[i]]+=1
            if dic_s[s[i]] == dic_t[s[i]]:
                count+=1
        
        
            if count == required:
                while(j<=i):
                    dic_s[s[j]]-=1
                    if dic_s[s[j]] < dic_t[s[j]]:
                        if pair[0] > i - j + 1:
                            pair = (i-j+1, s[j:i+1])
                        j+=1  
                        count-=1
                        break
                    j+=1
        print(pair[0])
        print(count)
        return pair[1]