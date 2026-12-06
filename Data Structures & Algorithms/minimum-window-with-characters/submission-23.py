class Solution:
    def minWindow(self, s: str, t: str) -> str:
        window, tdict = {}, {}
        start, have, need = 0, 0, len(t)
        min_len = float("inf")
        res = [-1, -1]

        for ch in t:
            tdict[ch] = tdict.get(ch, 0) + 1

        for end, c in enumerate(s):
            window[c] = window.get(c, 0) + 1
            if c in tdict and window[c] <= tdict[c]:
                have += 1

            while have == need:
                if min_len > end - start + 1:
                    min_len = end - start + 1
                    res = [start, end]
                
                window[s[start]] -= 1
                if s[start] in tdict and window[s[start]] < tdict[s[start]]:
                    have -= 1

                start += 1

        start, end = res
        return s[start:end+1] if min_len != float("inf") else ""