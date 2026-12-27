# 3894. Traffic Signal Color

**Date:** 2026-12-27 (Daily Challenge)  
**Difficulty:** Easy  
**Tags:** Math, String, Simulation  
**LeetCode Link:** [https://leetcode.com/problems/traffic-signal-color/](https://leetcode.com/problems/traffic-signal-color/)

---

## Problem Description

You are given an integer `timer` representing the remaining time (in seconds) on a traffic signal.



The signal follows these rules:


	
- If `timer == 0`, the signal is `"Green"`
	
- If `timer == 30`, the signal is `"Orange"`
	
- If `30 



Return the current state of the signal. If none of the above conditions are met, return `"Invalid"`.



 


Example 1:




**Input:** timer = 60



**Output:** "Red"



**Explanation:**



Since `timer = 60`, and `30 



Example 2:




**Input:** timer = 5



**Output:** "Invalid"



**Explanation:**



Since `timer = 5`, it does not satisfy any of the given conditions, the answer is `"Invalid"`.




 


**Constraints:**


	
- `0
