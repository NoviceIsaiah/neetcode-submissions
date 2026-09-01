class Solution:

    def encode(self, strs: List[str]) -> str:
        returnStr = ""

        for words in strs: 
            returnStr += words + "😜"
        return returnStr
    def decode(self, s: str) -> List[str]:
        newList = s.split("😜")
        newList.pop()
        return newList #if s != "" else []
        
