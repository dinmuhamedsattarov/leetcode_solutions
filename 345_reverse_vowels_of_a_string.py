class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        a = []

        for i in range(len(s)):
            if s[i] == 'A':
                a.append('A')
            if s[i] == 'a':
                a.append('a')
            if s[i] == 'E':
                a.append('E')
            if s[i] == 'e':
                a.append('e')
            if s[i] == 'I':
                a.append('I')
            if s[i] == 'i':
                a.append('i')
            if s[i] == 'O':
                a.append('O')
            if s[i] == 'o':
                a.append('o')
            if s[i] == 'u':
                a.append('u')
            if s[i] == 'U':
                a.append('U')

        b = a[::-1]
        c = ['A','a','E','e','I','i','O','o','U','u']
        ans = ""
        j = 0
        for i in range(len(s)):
            if s[i] in c:
                ans += b[j]
                j += 1
            else:
                ans += s[i]
            
        return ans