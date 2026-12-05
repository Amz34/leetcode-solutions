# 3561. Resulting String After Adjacent Removals

**Date:** 2026-12-05 (Daily Challenge)  
**Difficulty:** Medium  
**Tags:** String, Stack, Simulation  
**LeetCode Link:** [https://leetcode.com/problems/resulting-string-after-adjacent-removals/](https://leetcode.com/problems/resulting-string-after-adjacent-removals/)

---

## Problem Description

You are given a string `s` consisting of lowercase English letters.



You **must** repeatedly perform the following operation while the string `s` has **at least** two **consecutive **characters:


	
- Remove the **leftmost** pair of **adjacent** characters in the string that are **consecutive** in the alphabet, in either order (e.g., `&#39;a&#39;` and `&#39;b&#39;`, or `&#39;b&#39;` and `&#39;a&#39;`).
	
- Shift the remaining characters to the left to fill the gap.




Return the resulting string after no more operations can be performed.



**Note:** Consider the alphabet as circular, thus `&#39;a&#39;` and `&#39;z&#39;` are consecutive.



 


Example 1:




**Input:** s = "abc"



**Output:** "c"



**Explanation:**


	
- Remove `"ab"` from the string, leaving `"c"` as the remaining string.
	
- No further operations are possible. Thus, the resulting string after all possible removals is `"c"`.





Example 2:




**Input:** s = "adcb"



**Output:** ""



**Explanation:**


	
- Remove `"dc"` from the string, leaving `"ab"` as the remaining string.
	
- Remove `"ab"` from the string, leaving `""` as the remaining string.
	
- No further operations are possible. Thus, the resulting string after all possible removals is `""`.





Example 3:




**Input:** s = "zadb"



**Output:** "db"



**Explanation:**


	
- Remove `"za"` from the string, leaving `"db"` as the remaining string.
	
- No further operations are possible. Thus, the resulting string after all possible removals is `"db"`.





 


**Constraints:**


	
- `1 5`
	
- `s` consists only of lowercase English letters.
