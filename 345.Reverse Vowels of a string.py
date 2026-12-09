class Solution:
    def reverseVowels(self, s: str) -> str:

        s = list(s)
        vowels = "aeiouAEIOU"
        i = 0 
        j = len(s)-1

        while i < j:
            if s[i] is not vowels:
                i += 1
            elif s[j] is not vowels:
                j -= 1
            else:
                s[i],s[j] = s[j],s[i]
                    i += 1
                    j -= 1
        return"".join(s)
