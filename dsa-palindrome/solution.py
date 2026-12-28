def solve(s: str) -> str:
    """
    s: any string (case matters)

    Returns:
        The longest palindromic substring of s. If several have the same
        length, return the one that starts earliest. "" for an empty s.
        Aim for O(n^2) time.
    """
    n = len(s)
    ans = ''
    maxi = 0
    for i in range(n):
        
        # checking odd length palindrome
        temp = s[i]
        lnt = 1
        j = 1
        while True:
            if i-j >=0 and i+j <n and s[i-j] == s[i+j]:
                temp = s[i-j] + temp + s[i+j]
                lnt +=2
                j+=1
            else: 
                break

        if lnt > maxi:
            ans = temp
            maxi = lnt

        # checking even length palindrome
        temp = s[i]
        lnt = 1
        j=1
        k=1
        if i-j>=0 and temp == s[i-j]:
            temp = s[i-j] + temp
            j+=1
            lnt+=1
        elif i+k<n and temp == s[i+k]:
            temp = s[i+j] + temp
            k+=1
            lnt+=1
        
        while True:
            if i-j >=0 and i+k <n and s[i-j] == s[i+k]:
                temp = s[i-j] + temp + s[i+k]
                lnt +=2
                j+=1
                k+=1
            else: 
                break

        if lnt > maxi:
            ans = temp
            maxi = lnt

    return ans
