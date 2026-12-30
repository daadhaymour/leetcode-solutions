# time and space complexity: O(m +n) for both encode and decode functions
class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return ""
        sizes, res = [], []

        for s in strs:
            sizes.append(len(s))
        for sz in sizes:
            res.append(str(sz))
            res.append(',')
        res.append('#')
        res.extend(strs)
        return ''.join(res)


    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        sizes = []
        strs = []

        i = 0

        while s[i] != "#":
            j = i
            while s[j] != ",":
                j += 1
            sizes.append(int(s[i:j]))
            i = j + 1
        i += 1
        for si in sizes:
            strs.append(s[i:i + si])
            i += si
        return strs

                
        
        

