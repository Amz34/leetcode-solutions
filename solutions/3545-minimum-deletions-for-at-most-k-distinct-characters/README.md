# 3545. Minimum Deletions for At Most K Distinct Characters

**Date:** 2026-12-22 (Daily Challenge)  
**Difficulty:** Easy  
**Tags:** Hash Table, String, Greedy, Sorting, Counting  
**LeetCode Link:** [https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/)

---

## Problem Description

You are given a string `s` consisting of lowercase English letters, and an integer `k`.



Your task is to delete some (possibly none) of the characters in the string so that the number of **distinct** characters in the resulting string is **at most** `k`.



Return the **minimum** number of deletions required to achieve this.



 


Example 1:




**Input:** s = "abc", k = 2



**Output:** 1



**Explanation:**


	
- `s` has three distinct characters: `&#39;a&#39;`, `&#39;b&#39;` and `&#39;c&#39;`, each with a frequency of 1.
	
- Since we can have at most `k = 2` distinct characters, remove all occurrences of any one character from the string.
	
- For example, removing all occurrences of `&#39;c&#39;` results in at most `k` distinct characters. Thus, the answer is 1.





Example 2:




**Input:** s = "aabb", k = 2



**Output:** 0



**Explanation:**


	
- `s` has two distinct characters (`&#39;a&#39;` and `&#39;b&#39;`) with frequencies of 2 and 2, respectively.
	
- Since we can have at most `k = 2` distinct characters, no deletions are required. Thus, the answer is 0.





Example 3:




**Input:** s = "yyyzz", k = 1



**Output:** 2



**Explanation:**


	
- `s` has two distinct characters (`&#39;y&#39;` and `&#39;z&#39;`) with frequencies of 3 and 2, respectively.
	
- Since we can have at most `k = 1` distinct character, remove all occurrences of any one character from the string.
	
- Removing all `&#39;z&#39;` results in at most `k` distinct characters. Thus, the answer is 2.





 


**Constraints:**


	
- `1
