# 3983. Subsequence After One Replacement

**Date:** 2026-12-11 (Daily Challenge)  
**Difficulty:** Medium  
**Tags:** Two Pointers, String  
**LeetCode Link:** [https://leetcode.com/problems/subsequence-after-one-replacement/](https://leetcode.com/problems/subsequence-after-one-replacement/)

---

## Problem Description

You are given two strings `s` and `t` consisting of lowercase English letters.



You may choose **at most** one index in `s` and replace the character at that index with any lowercase English letter.



Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.



 


Example 1:




**Input:** s = "cat", t = "chat"



**Output:** true



**Explanation:**


	
- Replace `s[1]` from `&#39;a&#39;` to `&#39;h&#39;`. The resulting string is `"cht"`.
	
- `"cht"` is a subsequence of `"chat"` because we can match `&#39;c&#39;`, `&#39;h&#39;`, and `&#39;t&#39;` in order.





Example 2:




**Input:** s = "plane", t = "apple"



**Output:** false



**Explanation:**


	
- The characters `&#39;p&#39;`, `&#39;l&#39;`, and `&#39;e&#39;` can be matched in `t`, but the remaining characters cannot be matched while preserving the required order.
	
- Even after replacing any one character in `s`, it is impossible to make `s` a subsequence of `t`.





 


**Constraints:**


	
- `1 5`
	
- `s` and `t` consist only of lowercase English letters.
