class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "%&&**&&%"
        fixed_string = "%#*#%"
        result_string = ""
        for string in strs:
            result_string += fixed_string
            result_string += string
        return result_string[5:]
    def decode(self, s: str) -> List[str]:
        if s == "%&&**&&%":
            return []
        strs = []
        initial_pointer = 0
        final_pointer = 0
        for i in range(len(s)-4):
            print("###i = {}", i)
            if s[i:i+5] == "%#*#%":

                final_pointer = i
                print("###final_pointer = {}", final_pointer)
                strs.append(s[initial_pointer : final_pointer])
                initial_pointer = i + 5
                final_pointer = i + 5
                print("###inital_pointer = {}",final_pointer)

            
        strs.append(s[initial_pointer:])
        return strs

