class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        count = 1
        l=[]
        for i in word:
            if i!= ch:
                count+=1
            else:
                break
        if count == len(word)+1:
            return word
        else:
            d = word[0:count][::-1]
            l[:] = d[::]
            for i in range(count,len(word)):
                l.append(word[i])
            return "".join(l)
        
        
        
        