class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        index = 0
        ans = ""
        while True:
            for word in strs:
                # Check string boundary
                if index >= len(word):
                    return ans
                # Check character mismatch
                if word[index] != strs[0][index]:
                    return ans

            # All strings matched at this index
            ans += strs[0][index]
            index += 1