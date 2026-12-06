class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window, tdict = {}, {}
        start, have, need = 0, 0, len(t)
        min_len = float("infinity")
        res = ""

        if need > len(s):
            return ""

        for ch in t:
            tdict[ch] = tdict.get(ch, 0) + 1

        for ch in t:
            window[ch] = window.get(ch, 0)

        for end, c in enumerate(s):
            if c in tdict:
                if window[c] < tdict[c]:
                    have += 1
                window[c] = window.get(c) + 1
                
           # print(start, end, window, have, need)
            while start <= end and have == need:
                if have == need and min_len > end - start + 1:
                    min_len = min(min_len, end - start + 1)
                    res = s[start:end+1]
                #print(res, have, need, window)
                if s[start] in window:
                    if window[s[start]] == tdict[s[start]]:
                        have -= 1
                    window[s[start]] -= 1

                start += 1

        return res