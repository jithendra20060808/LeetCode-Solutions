class Solution:
    def compress(self, chars: list[str]) -> int:
        s = []
        count = 1

        for i in range(1, len(chars)):
            if chars[i] == chars[i-1]:
                count += 1
            else:
                s.append(chars[i-1])
                if count > 1:
                    s.extend(str(count))
                count = 1

        if len(chars) > 0:
            s.append(chars[-1])
            if count > 1:
                s.extend(str(count))

        chars[:] = s
        return len(chars)