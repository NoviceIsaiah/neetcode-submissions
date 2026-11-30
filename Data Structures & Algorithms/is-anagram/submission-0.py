class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return false

        hashdict1 = dict()
        hashdict2 = dict()

        for i in s:
            hashdict1[i] = hashdict1.get(i, 0)
            hashdict1[i] = hashdict1.get(i) + 1
            
        for i in t:
            hashdict2[i] = hashdict2.get(i, 0)
            hashdict2[i] = hashdict2.get(i) + 1

        print(hashdict1)
        print(hashdict2)

        keys1 = hashdict1.keys()
        keys2 = hashdict2.keys()

        print(keys1)
        print(keys2)

        values1 = hashdict1.values()
        values2 = hashdict2.values()

        print(values1)
        print(values2)

        for i in keys1:
            if i in hashdict2:
                if hashdict1.get(i) == hashdict2.get(i):
                    continue
                else:
                    return False
            return False

        return True
