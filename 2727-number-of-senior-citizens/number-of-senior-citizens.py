class Solution:
    def countSeniors(self, details: List[str]) -> int:
        a = []
        count = 0
        for i in details:
            a.append(i[11:13])
        for i in a:
            if int(i) > 60:
                count+=1
        return count
        

        