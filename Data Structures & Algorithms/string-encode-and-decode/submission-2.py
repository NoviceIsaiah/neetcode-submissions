class Solution:

    def encode(self, strs: List[str]) -> str:
        returnStr = ""

        for words in strs: 
            returnStr += words + "😜"
        return returnStr
    def decode(self, s: str) -> List[str]:
        return s.split("😜") #if s != "" else []
        
