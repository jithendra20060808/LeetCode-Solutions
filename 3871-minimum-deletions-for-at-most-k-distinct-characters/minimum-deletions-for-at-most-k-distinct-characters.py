class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        l =[]
        m = []
        for i in s:
            d[i] = d.get(i,0)+1
        for key,value in d.items():
                l.append(key)
                m.append(value)
        m.sort(reverse =True)
        dis = len(l)
        if k >= dis:
                return 0
        elif k ==0:
                return len(s)
        else:
                x = dis -k
                n=m[-x:][::-1]
        return sum(n)
            

            


        