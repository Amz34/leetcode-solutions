# 2301. Match Substring After Replacement

**Date:** 2026-12-09 (Daily Challenge)  
**Difficulty:** Hard  
**Tags:** Array, Hash Table, String, String Matching  
**LeetCode Link:** [https://leetcode.com/problems/match-substring-after-replacement/](https://leetcode.com/problems/match-substring-after-replacement/)

---

## Problem Description

You are given two strings `s` and `sub`. You are also given a 2D character array `mappings` where `mappings[i] = [oldi, newi]` indicates that you may perform the following operation **any** number of times:


	
- **Replace** a character `oldi` of `sub` with `newi`.




Each character in `sub` **cannot** be replaced more than once.



Return `true`* if it is possible to make *`sub`* a substring of *`s`* by replacing zero or more characters according to *`mappings`. Otherwise, return `false`.



A **substring** is a contiguous non-empty sequence of characters within a string.



 


Example 1:

```

**Input:** s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
**Output:** true
**Explanation:** Replace the first &#39;e&#39; in sub with &#39;3&#39; and &#39;t&#39; in sub with &#39;7&#39;.
Now sub = "l3e7" is a substring of s, so we return true.
```



Example 2:

```

**Input:** s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
**Output:** false
**Explanation:** The string "f00l" is not a substring of s and no replacements can be made.
Note that we cannot replace &#39;0&#39; with &#39;o&#39;.

```



Example 3:

```

**Input:** s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
**Output:** true
**Explanation:** Replace the first and second &#39;e&#39; in sub with &#39;3&#39; and &#39;d&#39; in sub with &#39;b&#39;.
Now sub = "l33tb" is a substring of s, so we return true.


```



 


**Constraints:**


	
- `1 i != newi`
	
- `s` and `sub` consist of uppercase and lowercase English letters and digits.
	
- `oldi` and `newi` are either uppercase or lowercase English letters or digits.
