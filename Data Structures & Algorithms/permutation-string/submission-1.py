class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2) :
            return False

        d1 , d2 = {chr(ord('a')+i): 0 for i in range(26)}, {chr(ord('a')+i): 0 for i in range(26)}

        l = 0

        for i in range(len(s1)):
            d1[s1[i]] += 1
            d2[s2[i]] += 1
        
        matches = 0

        for i in range(26):
            if d1[chr(ord('a')+i)] == d2[chr(ord('a')+i)] :
                matches+=1
        
        if matches == 26:
            return True
        

        for i in range(len(s1),len(s2)):
            if d1[s2[i-len(s1)]] == d2[s2[i-len(s1)]]:
                matches-=1

            if d1[s2[i]] == d2[s2[i]]: 
                matches-=1
            
            d2[s2[i-len(s1)]] -=1
            d2[s2[i]]+=1

            if d1[s2[i-len(s1)]] == d2[s2[i-len(s1)]]:
                matches+=1

            if d1[s2[i]] == d2[s2[i]] : 
                matches+=1 

            print(matches)
            if matches == 26:
                return True
        

        return False
             

         