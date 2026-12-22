class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = {}
        count=0
        l =[]
        m = []
        for i in s:
            d[i] = d.get(i,0)+1
        d = dict(sorted(d.items(), key=lambda x: x[1], reverse=True))
        for key,value in d.items():
                l.append(key)
                m.append(value)
        dis = len(l)
        if k >= dis:
                return 0
        elif k ==0:
                return len(s)
        else:
                x = dis -k
                n=m[-x:][::-1]
        return sum(n)
            

            


        