# ⚡ LeetCode Solutions Vault & Algorithmic Excellence

<p align="center">
  <a href="https://github.com/Amz34/leetcode-solutions/actions/workflows/ci.yml"><img src="https://github.com/Amz34/leetcode-solutions/actions/workflows/ci.yml/badge.svg" alt="CI Testbench" /></a>
  <a href="https://github.com/Amz34/leetcode-solutions/actions/workflows/leetcode-sync.yml"><img src="https://github.com/Amz34/leetcode-solutions/actions/workflows/leetcode-sync.yml/badge.svg" alt="Cloud Sync" /></a>
  <img src="https://img.shields.io/badge/Language-Python%20%7C%20Rust%20%7C%20C%2B%2B-blue?style=flat-square" alt="Polyglot" />
  <img src="https://img.shields.io/badge/Pre--Flight-0.05ms-00B8A3?style=flat-square" alt="Latency" />
</p>

<div align="center">
  <a href="https://leetcode.com/u/amz34/">
    <img src="https://leetcard.jacoblin.cool/amz34?theme=dark&font=Ubuntu" alt="LeetCode Stats" />
  </a>
</div>

---

### 📊 Real-Time Metrics & Breakdown

| Category | Metric | Status |
|:---|:---|:---|
| **Total Solved** | **70** | <img src="https://img.shields.io/badge/LeetCode-70%20Solved-blue?style=flat-square&logo=leetcode" /> |
| **Easy** | **21** | <img src="https://img.shields.io/badge/Easy-21-00B8A3?style=flat-square" /> |
| **Medium** | **34** | <img src="https://img.shields.io/badge/Medium-34-FFC01E?style=flat-square" /> |
| **Hard** | **15** | <img src="https://img.shields.io/badge/Hard-15-FF375F?style=flat-square" /> |
| **Sync Engine** | Stealth Chromium Daemon | `Operational` (2h Interval + GitHub Actions) |

---

### 🏆 Blind 75 & NeetCode 150 Curriculum Progress

| Algorithmic Domain | Progress Bar | Solved / Total |
|:---|:---:|:---:|
| **Arrays & Hashing** | `██████████` | **8 / 8** (100%) |
| **Two Pointers** | `██████████` | **5 / 5** (100%) |
| **Sliding Window** | `░░░░░░░░░░` | **0 / 5** (0%) |
| **Stack** | `░░░░░░░░░░` | **0 / 7** (0%) |
| **Binary Search** | `░░░░░░░░░░` | **0 / 7** (0%) |
| **Linked List** | `░░░░░░░░░░` | **0 / 8** (0%) |
| **Trees** | `░░░░░░░░░░` | **0 / 15** (0%) |
| **Tries** | `░░░░░░░░░░` | **0 / 3** (0%) |
| **Heap / Priority Queue** | `░░░░░░░░░░` | **0 / 7** (0%) |
| **Backtracking** | `░░░░░░░░░░` | **0 / 9** (0%) |
| **Graphs** | `░░░░░░░░░░` | **0 / 9** (0%) |
| **1-D Dynamic Programming** | `░░░░░░░░░░` | **1 / 12** (8%) |
| **Intervals** | `░░░░░░░░░░` | **0 / 3** (0%) |
| **Math & Geometry** | `░░░░░░░░░░` | **0 / 5** (0%) |
| **Bit Manipulation** | `░░░░░░░░░░` | **0 / 5** (0%) |

---

## 🚀 Enterprise Architecture

1. **Stealth Headless Chromium Automation (`tools/headless_chromium_sync.py`)**:
   - Driven by **Patchright** (stealth Playwright fork) and real Google Chrome to bypass Cloudflare bot shields.
   - Runs locally on schedule (every 2 hours via cron) to extract full code, runtimes, and memory percentiles.
2. **Cloud-Native Auto-Sync (`.github/workflows/leetcode-sync.yml`)**:
   - Secondary cloud backup running on GitHub Actions every 6 hours using encrypted repository secrets.
3. **Daily Morning POTD Dispatcher (`tools/daily_potd_dispatch.py`)**:
   - Wakes up daily at 06:00 UTC (09:00 Riyadh), scaffolds daily challenge templates in Python, Rust, and C++, and delivers morning Telegram alerts.
4. **VM / IDE Bi-Directional CLI (`tools/leetcode_cli.py`)**:
   - Integrated CLI workflow with curriculum progress tracking, instant next-problem recommendation, and local testbench execution.

---

## 🛠️ CLI Commands (On VM / Dev Environment)

```bash
# Check LeetCode profile connection & stats
./tools/leetcode_cli.py status

# Inspect Blind 75 / NeetCode 150 topic progress
./tools/leetcode_cli.py curriculum

# Recommend & scaffold next high-yield problem automatically
./tools/leetcode_cli.py next
./tools/leetcode_cli.py next --topic dp
./tools/leetcode_cli.py next --topic graphs

# Fetch today's LeetCode Problem of the Day (POTD)
./tools/leetcode_cli.py daily

# Run fast local pre-flight testbench (catch bugs in <0.05ms)
./tools/leetcode_cli.py test solutions/0001-two-sum/solution.py

# Submit solution directly to LeetCode with instant testcase run & auto-push
./tools/leetcode_cli.py submit solutions/0001-two-sum/solution.py --git

# Regenerate dynamic README dashboard & table
./tools/leetcode_cli.py dashboard
```

---

## 📂 Algorithmic Solutions Index

| # | Title | Difficulty | Solution | Performance |
|:---:|:---|:---:|:---:|:---:|
| 0001 | [Two Sum](https://leetcode.com/problems/two-sum/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/0001-two-sum/solution.cpp) · [`Python`](./solutions/0001-two-sum/solution.py) · [`Rust`](./solutions/0001-two-sum/solution.rs) | `1 ms` |
| 0011 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0011-container-with-most-water/solution.cpp) · [`Python`](./solutions/0011-container-with-most-water/solution.py) · [`Rust`](./solutions/0011-container-with-most-water/solution.rs) | `Verified` |
| 0015 | [3Sum](https://leetcode.com/problems/3sum/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0015-3sum/solution.cpp) · [`Python`](./solutions/0015-3sum/solution.py) · [`Rust`](./solutions/0015-3sum/solution.rs) | `Verified` |
| 0036 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0036-valid-sudoku/solution.cpp) · [`Python`](./solutions/0036-valid-sudoku/solution.py) · [`Rust`](./solutions/0036-valid-sudoku/solution.rs) | `Verified` |
| 0042 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/0042-trapping-rain-water/solution.cpp) · [`Python`](./solutions/0042-trapping-rain-water/solution.py) · [`Rust`](./solutions/0042-trapping-rain-water/solution.rs) | `Verified` |
| 0049 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0049-group-anagrams/solution.cpp) · [`Python`](./solutions/0049-group-anagrams/solution.py) · [`Rust`](./solutions/0049-group-anagrams/solution.rs) | `Verified` |
| 0070 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/0070-climbing-stairs/solution.cpp) · [`Python`](./solutions/0070-climbing-stairs/solution.py) · [`Rust`](./solutions/0070-climbing-stairs/solution.rs) | `Verified` |
| 0125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/0125-valid-palindrome/solution.cpp) · [`Python`](./solutions/0125-valid-palindrome/solution.py) · [`Rust`](./solutions/0125-valid-palindrome/solution.rs) | `Verified` |
| 0128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0128-longest-consecutive-sequence/solution.cpp) · [`Python`](./solutions/0128-longest-consecutive-sequence/solution.py) · [`Rust`](./solutions/0128-longest-consecutive-sequence/solution.rs) | `Verified` |
| 0167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0167-two-sum-ii-input-array-is-sorted/solution.cpp) · [`Python`](./solutions/0167-two-sum-ii-input-array-is-sorted/solution.py) · [`Rust`](./solutions/0167-two-sum-ii-input-array-is-sorted/solution.rs) | `Verified` |
| 0217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/0217-contains-duplicate/solution.cpp) · [`Python`](./solutions/0217-contains-duplicate/solution.py) · [`Rust`](./solutions/0217-contains-duplicate/solution.rs) | `Verified` |
| 0238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0238-product-of-array-except-self/solution.cpp) · [`Python`](./solutions/0238-product-of-array-except-self/solution.py) · [`Rust`](./solutions/0238-product-of-array-except-self/solution.rs) | `Verified` |
| 0242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/0242-valid-anagram/solution.cpp) · [`Python`](./solutions/0242-valid-anagram/solution.py) · [`Rust`](./solutions/0242-valid-anagram/solution.rs) | `Verified` |
| 0278 | [First Bad Version](https://leetcode.com/problems/first-bad-version/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/0278-first-bad-version/solution.cpp) · [`Python`](./solutions/0278-first-bad-version/solution.py) · [`Rust`](./solutions/0278-first-bad-version/solution.rs) | `Verified` |
| 0319 | [Bulb Switcher](https://leetcode.com/problems/bulb-switcher/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0319-bulb-switcher/solution.cpp) · [`Python`](./solutions/0319-bulb-switcher/solution.py) · [`Rust`](./solutions/0319-bulb-switcher/solution.rs) | `Verified` |
| 0347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0347-top-k-frequent-elements/solution.cpp) · [`Python`](./solutions/0347-top-k-frequent-elements/solution.py) · [`Rust`](./solutions/0347-top-k-frequent-elements/solution.rs) | `Verified` |
| 0672 | [Bulb Switcher II](https://leetcode.com/problems/bulb-switcher-ii/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/0672-bulb-switcher-ii/solution.cpp) · [`Python`](./solutions/0672-bulb-switcher-ii/solution.py) · [`Rust`](./solutions/0672-bulb-switcher-ii/solution.rs) | `Verified` |
| 1201 | [Ugly Number III](https://leetcode.com/problems/ugly-number-iii/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/1201-ugly-number-iii/solution.cpp) · [`Python`](./solutions/1201-ugly-number-iii/solution.py) · [`Rust`](./solutions/1201-ugly-number-iii/solution.rs) | `Verified` |
| 1202 | [Smallest String With Swaps](https://leetcode.com/problems/smallest-string-with-swaps/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/1202-smallest-string-with-swaps/solution.cpp) · [`Python`](./solutions/1202-smallest-string-with-swaps/solution.py) · [`Rust`](./solutions/1202-smallest-string-with-swaps/solution.rs) | `Verified` |
| 1203 | [Sort Items by Groups Respecting Dependencies](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/1203-sort-items-by-groups-respecting-dependencies/solution.cpp) · [`Python`](./solutions/1203-sort-items-by-groups-respecting-dependencies/solution.py) · [`Rust`](./solutions/1203-sort-items-by-groups-respecting-dependencies/solution.rs) | `Verified` |
| 1267 | [Count Servers that Communicate](https://leetcode.com/problems/count-servers-that-communicate/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/1267-count-servers-that-communicate/solution.cpp) · [`Python`](./solutions/1267-count-servers-that-communicate/solution.py) · [`Rust`](./solutions/1267-count-servers-that-communicate/solution.rs) | `14 ms` |
| 1352 | [Product of the Last K Numbers](https://leetcode.com/problems/product-of-the-last-k-numbers/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/1352-product-of-the-last-k-numbers/solution.cpp) · [`Python`](./solutions/1352-product-of-the-last-k-numbers/solution.py) · [`Rust`](./solutions/1352-product-of-the-last-k-numbers/solution.rs) | `Verified` |
| 1357 | [Apply Discount Every n Orders](https://leetcode.com/problems/apply-discount-every-n-orders/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/1357-apply-discount-every-n-orders/solution.cpp) · [`Python`](./solutions/1357-apply-discount-every-n-orders/solution.py) · [`Rust`](./solutions/1357-apply-discount-every-n-orders/solution.rs) | `Verified` |
| 1524 | [Number of Sub-arrays With Odd Sum](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/1524-number-of-sub-arrays-with-odd-sum/solution.cpp) · [`Python`](./solutions/1524-number-of-sub-arrays-with-odd-sum/solution.py) · [`Rust`](./solutions/1524-number-of-sub-arrays-with-odd-sum/solution.rs) | `Verified` |
| 1606 | [Find Servers That Handled Most Number of Requests](https://leetcode.com/problems/find-servers-that-handled-most-number-of-requests/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/1606-find-servers-that-handled-most-number-of-requests/solution.cpp) · [`Python`](./solutions/1606-find-servers-that-handled-most-number-of-requests/solution.py) · [`Rust`](./solutions/1606-find-servers-that-handled-most-number-of-requests/solution.rs) | `Verified` |
| 1791 | [Find Center of Star Graph](https://leetcode.com/problems/find-center-of-star-graph/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/1791-find-center-of-star-graph/solution.cpp) · [`Python`](./solutions/1791-find-center-of-star-graph/solution.py) · [`Rust`](./solutions/1791-find-center-of-star-graph/solution.rs) | `Verified` |
| 1796 | [Second Largest Digit in a String](https://leetcode.com/problems/second-largest-digit-in-a-string/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/1796-second-largest-digit-in-a-string/solution.cpp) · [`Python`](./solutions/1796-second-largest-digit-in-a-string/solution.py) · [`Rust`](./solutions/1796-second-largest-digit-in-a-string/solution.rs) | `Verified` |
| 1844 | [Replace All Digits with Characters](https://leetcode.com/problems/replace-all-digits-with-characters/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/1844-replace-all-digits-with-characters/solution.cpp) · [`Python`](./solutions/1844-replace-all-digits-with-characters/solution.py) · [`Rust`](./solutions/1844-replace-all-digits-with-characters/solution.rs) | `Verified` |
| 1961 | [Check If String Is a Prefix of Array](https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/1961-check-if-string-is-a-prefix-of-array/solution.cpp) · [`Python`](./solutions/1961-check-if-string-is-a-prefix-of-array/solution.py) · [`Rust`](./solutions/1961-check-if-string-is-a-prefix-of-array/solution.rs) | `Verified` |
| 1992 | [Find All Groups of Farmland](https://leetcode.com/problems/find-all-groups-of-farmland/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/1992-find-all-groups-of-farmland/solution.cpp) · [`Python`](./solutions/1992-find-all-groups-of-farmland/solution.py) · [`Rust`](./solutions/1992-find-all-groups-of-farmland/solution.rs) | `Verified` |
| 2053 | [Kth Distinct String in an Array](https://leetcode.com/problems/kth-distinct-string-in-an-array/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/2053-kth-distinct-string-in-an-array/solution.cpp) · [`Python`](./solutions/2053-kth-distinct-string-in-an-array/solution.py) · [`Rust`](./solutions/2053-kth-distinct-string-in-an-array/solution.rs) | `Verified` |
| 2060 | [Check if an Original String Exists Given Two Encoded Strings](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/2060-check-if-an-original-string-exists-given-two-encoded-strings/solution.cpp) · [`Python`](./solutions/2060-check-if-an-original-string-exists-given-two-encoded-strings/solution.py) · [`Rust`](./solutions/2060-check-if-an-original-string-exists-given-two-encoded-strings/solution.rs) | `Verified` |
| 2076 | [Process Restricted Friend Requests](https://leetcode.com/problems/process-restricted-friend-requests/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/2076-process-restricted-friend-requests/solution.cpp) · [`Python`](./solutions/2076-process-restricted-friend-requests/solution.py) · [`Rust`](./solutions/2076-process-restricted-friend-requests/solution.rs) | `Verified` |
| 2086 | [Minimum Number of Food Buckets to Feed the Hamsters](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/2086-minimum-number-of-food-buckets-to-feed-the-hamsters/solution.cpp) · [`Python`](./solutions/2086-minimum-number-of-food-buckets-to-feed-the-hamsters/solution.py) · [`Rust`](./solutions/2086-minimum-number-of-food-buckets-to-feed-the-hamsters/solution.rs) | `Verified` |
| 2088 | [Count Fertile Pyramids in a Land](https://leetcode.com/problems/count-fertile-pyramids-in-a-land/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/2088-count-fertile-pyramids-in-a-land/solution.cpp) · [`Python`](./solutions/2088-count-fertile-pyramids-in-a-land/solution.py) · [`Rust`](./solutions/2088-count-fertile-pyramids-in-a-land/solution.rs) | `Verified` |
| 2097 | [Valid Arrangement of Pairs](https://leetcode.com/problems/valid-arrangement-of-pairs/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/2097-valid-arrangement-of-pairs/solution.cpp) · [`Python`](./solutions/2097-valid-arrangement-of-pairs/solution.py) · [`Rust`](./solutions/2097-valid-arrangement-of-pairs/solution.rs) | `Verified` |
| 2104 | [Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/2104-sum-of-subarray-ranges/solution.cpp) · [`Python`](./solutions/2104-sum-of-subarray-ranges/solution.py) · [`Rust`](./solutions/2104-sum-of-subarray-ranges/solution.rs) | `Verified` |
| 2124 | [Check if All A's Appears Before All B's](https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/2124-check-if-all-as-appears-before-all-bs/solution.cpp) · [`Python`](./solutions/2124-check-if-all-as-appears-before-all-bs/solution.py) · [`Rust`](./solutions/2124-check-if-all-as-appears-before-all-bs/solution.rs) | `Verified` |
| 2243 | [Calculate Digit Sum of a String](https://leetcode.com/problems/calculate-digit-sum-of-a-string/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/2243-calculate-digit-sum-of-a-string/solution.cpp) · [`Python`](./solutions/2243-calculate-digit-sum-of-a-string/solution.py) · [`Rust`](./solutions/2243-calculate-digit-sum-of-a-string/solution.rs) | `Verified` |
| 2256 | [Minimum Average Difference](https://leetcode.com/problems/minimum-average-difference/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/2256-minimum-average-difference/solution.cpp) · [`Python`](./solutions/2256-minimum-average-difference/solution.py) · [`Rust`](./solutions/2256-minimum-average-difference/solution.rs) | `Verified` |
| 2262 | [Total Appeal of A String](https://leetcode.com/problems/total-appeal-of-a-string/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/2262-total-appeal-of-a-string/solution.cpp) · [`Python`](./solutions/2262-total-appeal-of-a-string/solution.py) · [`Rust`](./solutions/2262-total-appeal-of-a-string/solution.rs) | `Verified` |
| 2295 | [Replace Elements in an Array](https://leetcode.com/problems/replace-elements-in-an-array/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/2295-replace-elements-in-an-array/solution.cpp) · [`Python`](./solutions/2295-replace-elements-in-an-array/solution.py) · [`Rust`](./solutions/2295-replace-elements-in-an-array/solution.rs) | `Verified` |
| 2301 | [Match Substring After Replacement](https://leetcode.com/problems/match-substring-after-replacement/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/2301-match-substring-after-replacement/solution.cpp) · [`Python`](./solutions/2301-match-substring-after-replacement/solution.py) · [`Rust`](./solutions/2301-match-substring-after-replacement/solution.rs) | `Verified` |
| 2567 | [Minimum Score by Changing Two Elements](https://leetcode.com/problems/minimum-score-by-changing-two-elements/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/2567-minimum-score-by-changing-two-elements/solution.cpp) · [`Python`](./solutions/2567-minimum-score-by-changing-two-elements/solution.py) · [`Rust`](./solutions/2567-minimum-score-by-changing-two-elements/solution.rs) | `Verified` |
| 2911 | [Minimum Changes to Make K Semi-palindromes](https://leetcode.com/problems/minimum-changes-to-make-k-semi-palindromes/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/2911-minimum-changes-to-make-k-semi-palindromes/solution.cpp) · [`Python`](./solutions/2911-minimum-changes-to-make-k-semi-palindromes/solution.py) · [`Rust`](./solutions/2911-minimum-changes-to-make-k-semi-palindromes/solution.rs) | `Verified` |
| 2914 | [Minimum Number of Changes to Make Binary String Beautiful](https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/2914-minimum-number-of-changes-to-make-binary-string-beautiful/solution.cpp) · [`Python`](./solutions/2914-minimum-number-of-changes-to-make-binary-string-beautiful/solution.py) · [`Rust`](./solutions/2914-minimum-number-of-changes-to-make-binary-string-beautiful/solution.rs) | `Verified` |
| 3041 | [Maximize Consecutive Elements in an Array After Modification](https://leetcode.com/problems/maximize-consecutive-elements-in-an-array-after-modification/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/3041-maximize-consecutive-elements-in-an-array-after-modification/solution.cpp) · [`Python`](./solutions/3041-maximize-consecutive-elements-in-an-array-after-modification/solution.py) · [`Rust`](./solutions/3041-maximize-consecutive-elements-in-an-array-after-modification/solution.rs) | `Verified` |
| 3105 | [Longest Strictly Increasing or Strictly Decreasing Subarray](https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3105-longest-strictly-increasing-or-strictly-decreasing-subarray/solution.cpp) · [`Python`](./solutions/3105-longest-strictly-increasing-or-strictly-decreasing-subarray/solution.py) · [`Rust`](./solutions/3105-longest-strictly-increasing-or-strictly-decreasing-subarray/solution.rs) | `Verified` |
| 3331 | [Find Subtree Sizes After Changes](https://leetcode.com/problems/find-subtree-sizes-after-changes/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3331-find-subtree-sizes-after-changes/solution.cpp) · [`Python`](./solutions/3331-find-subtree-sizes-after-changes/solution.py) · [`Rust`](./solutions/3331-find-subtree-sizes-after-changes/solution.rs) | `Verified` |
| 3360 | [Stone Removal Game](https://leetcode.com/problems/stone-removal-game/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3360-stone-removal-game/solution.cpp) · [`Python`](./solutions/3360-stone-removal-game/solution.py) · [`Rust`](./solutions/3360-stone-removal-game/solution.rs) | `Verified` |
| 3364 | [Minimum Positive Sum Subarray ](https://leetcode.com/problems/minimum-positive-sum-subarray/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3364-minimum-positive-sum-subarray/solution.cpp) · [`Python`](./solutions/3364-minimum-positive-sum-subarray/solution.py) · [`Rust`](./solutions/3364-minimum-positive-sum-subarray/solution.rs) | `Verified` |
| 3411 | [Maximum Subarray With Equal Products](https://leetcode.com/problems/maximum-subarray-with-equal-products/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3411-maximum-subarray-with-equal-products/solution.cpp) · [`Python`](./solutions/3411-maximum-subarray-with-equal-products/solution.py) · [`Rust`](./solutions/3411-maximum-subarray-with-equal-products/solution.rs) | `Verified` |
| 3420 | [Count Non-Decreasing Subarrays After K Operations](https://leetcode.com/problems/count-non-decreasing-subarrays-after-k-operations/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/3420-count-non-decreasing-subarrays-after-k-operations/solution.cpp) · [`Python`](./solutions/3420-count-non-decreasing-subarrays-after-k-operations/solution.py) · [`Rust`](./solutions/3420-count-non-decreasing-subarrays-after-k-operations/solution.rs) | `Verified` |
| 3500 | [Minimum Cost to Divide Array Into Subarrays](https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/3500-minimum-cost-to-divide-array-into-subarrays/solution.cpp) · [`Python`](./solutions/3500-minimum-cost-to-divide-array-into-subarrays/solution.py) · [`Rust`](./solutions/3500-minimum-cost-to-divide-array-into-subarrays/solution.rs) | `Verified` |
| 3530 | [Maximum Profit from Valid Topological Order in DAG](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/3530-maximum-profit-from-valid-topological-order-in-dag/solution.cpp) · [`Python`](./solutions/3530-maximum-profit-from-valid-topological-order-in-dag/solution.py) · [`Rust`](./solutions/3530-maximum-profit-from-valid-topological-order-in-dag/solution.rs) | `Verified` |
| 3545 | [Minimum Deletions for At Most K Distinct Characters](https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3545-minimum-deletions-for-at-most-k-distinct-characters/solution.cpp) · [`Python`](./solutions/3545-minimum-deletions-for-at-most-k-distinct-characters/solution.py) · [`Rust`](./solutions/3545-minimum-deletions-for-at-most-k-distinct-characters/solution.rs) | `Verified` |
| 3561 | [Resulting String After Adjacent Removals](https://leetcode.com/problems/resulting-string-after-adjacent-removals/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3561-resulting-string-after-adjacent-removals/solution.cpp) · [`Python`](./solutions/3561-resulting-string-after-adjacent-removals/solution.py) · [`Rust`](./solutions/3561-resulting-string-after-adjacent-removals/solution.rs) | `Verified` |
| 3693 | [Climbing Stairs II](https://leetcode.com/problems/climbing-stairs-ii/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3693-climbing-stairs-ii/solution.cpp) · [`Python`](./solutions/3693-climbing-stairs-ii/solution.py) · [`Rust`](./solutions/3693-climbing-stairs-ii/solution.rs) | `Verified` |
| 3732 | [Maximum Product of Three Elements After One Replacement](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3732-maximum-product-of-three-elements-after-one-replacement/solution.cpp) · [`Python`](./solutions/3732-maximum-product-of-three-elements-after-one-replacement/solution.py) · [`Rust`](./solutions/3732-maximum-product-of-three-elements-after-one-replacement/solution.rs) | `Verified` |
| 3738 | [Longest Non-Decreasing Subarray After Replacing at Most One Element](https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element/solution.cpp) · [`Python`](./solutions/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element/solution.py) · [`Rust`](./solutions/3738-longest-non-decreasing-subarray-after-replacing-at-most-one-element/solution.rs) | `Verified` |
| 3789 | [Minimum Cost to Acquire Required Items](https://leetcode.com/problems/minimum-cost-to-acquire-required-items/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3789-minimum-cost-to-acquire-required-items/solution.cpp) · [`Python`](./solutions/3789-minimum-cost-to-acquire-required-items/solution.py) · [`Rust`](./solutions/3789-minimum-cost-to-acquire-required-items/solution.rs) | `Verified` |
| 3842 | [Toggle Light Bulbs](https://leetcode.com/problems/toggle-light-bulbs/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3842-toggle-light-bulbs/solution.cpp) · [`Python`](./solutions/3842-toggle-light-bulbs/solution.py) · [`Rust`](./solutions/3842-toggle-light-bulbs/solution.rs) | `Verified` |
| 3872 | [Longest Arithmetic Sequence After Changing At Most One Element](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3872-longest-arithmetic-sequence-after-changing-at-most-one-element/solution.cpp) · [`Python`](./solutions/3872-longest-arithmetic-sequence-after-changing-at-most-one-element/solution.py) · [`Rust`](./solutions/3872-longest-arithmetic-sequence-after-changing-at-most-one-element/solution.rs) | `Verified` |
| 3884 | [First Matching Character From Both Ends](https://leetcode.com/problems/first-matching-character-from-both-ends/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3884-first-matching-character-from-both-ends/solution.cpp) · [`Python`](./solutions/3884-first-matching-character-from-both-ends/solution.py) · [`Rust`](./solutions/3884-first-matching-character-from-both-ends/solution.rs) | `Verified` |
| 3894 | [Traffic Signal Color](https://leetcode.com/problems/traffic-signal-color/) | <img src="https://img.shields.io/badge/-Easy-00B8A3?style=flat-square" /> | [`Cpp`](./solutions/3894-traffic-signal-color/solution.cpp) · [`Python`](./solutions/3894-traffic-signal-color/solution.py) · [`Rust`](./solutions/3894-traffic-signal-color/solution.rs) | `Verified` |
| 3934 | [Smallest Unique Subarray](https://leetcode.com/problems/smallest-unique-subarray/) | <img src="https://img.shields.io/badge/-Hard-FF375F?style=flat-square" /> | [`Cpp`](./solutions/3934-smallest-unique-subarray/solution.cpp) · [`Python`](./solutions/3934-smallest-unique-subarray/solution.py) · [`Rust`](./solutions/3934-smallest-unique-subarray/solution.rs) | `Verified` |
| 3946 | [Maximum Number of Items From Sale I](https://leetcode.com/problems/maximum-number-of-items-from-sale-i/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3946-maximum-number-of-items-from-sale-i/solution.cpp) · [`Python`](./solutions/3946-maximum-number-of-items-from-sale-i/solution.py) · [`Rust`](./solutions/3946-maximum-number-of-items-from-sale-i/solution.rs) | `Verified` |
| 3947 | [Maximum Number of Items From Sale II](https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3947-maximum-number-of-items-from-sale-ii/solution.cpp) · [`Python`](./solutions/3947-maximum-number-of-items-from-sale-ii/solution.py) · [`Rust`](./solutions/3947-maximum-number-of-items-from-sale-ii/solution.rs) | `Verified` |
| 3964 | [Minimum Lights to Illuminate a Road](https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3964-minimum-lights-to-illuminate-a-road/solution.cpp) · [`Python`](./solutions/3964-minimum-lights-to-illuminate-a-road/solution.py) · [`Rust`](./solutions/3964-minimum-lights-to-illuminate-a-road/solution.rs) | `Verified` |
| 3983 | [Subsequence After One Replacement](https://leetcode.com/problems/subsequence-after-one-replacement/) | <img src="https://img.shields.io/badge/-Medium-FFC01E?style=flat-square" /> | [`Cpp`](./solutions/3983-subsequence-after-one-replacement/solution.cpp) · [`Python`](./solutions/3983-subsequence-after-one-replacement/solution.py) · [`Rust`](./solutions/3983-subsequence-after-one-replacement/solution.rs) | `Verified` |

---

*Architected and maintained autonomously by [Aamir Zameer (@Amz34)](https://github.com/Amz34) & Antigravity AI.*
