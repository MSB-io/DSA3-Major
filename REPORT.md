# Case Study No. 28: Customer Support Keyword Matcher

**Student:** Manthan Bhosale  
**PRN / Roll No.:** 150096724125  
**Course:** Data Structures and Algorithms - III  
**Algorithm:** Aho-Corasick Multi-Pattern Matching (Trie and Failure Links)

---

## 1. Problem Analysis and Algorithm Selection

A customer support platform must scan incoming messages for many keywords (such as `refund`, `cancel`, `urgent`, `crash`, and `error`). The platform must report each match and its start index.

- **Naive approach or KMP per keyword:** The program scans the message once for each of $k$ keywords. This takes $O(k \cdot n)$ time and becomes slow when the keyword list grows.
- **Aho-Corasick:** The algorithm puts all $k$ keywords into one **Trie** and adds **failure links** with BFS. When a character does not match, the matcher follows a failure link to the longest matching suffix in the Trie. It does not restart from the root. This scans the full message in **one pass**.

---

## 2. How It Works

1. **Build the Trie:** Insert each keyword into a character Trie. Store each completed keyword in `node.output`.
2. **Build Failure Links (BFS):**
   - Set the failure link of each depth-1 node to `root`.
   - For each deeper node, follow the failure link of its parent until you find a node with the same character transition (or `root`).
   - Copy `child.fail.output` into `child.output` so the matcher also finds overlapping keywords.
3. **Scan in One Pass:** Read the message character by character. Follow failure links on mismatches. Record `(keyword, index - len(keyword) + 1)` when `node.output` is not empty.

---

## 3. Complexity Analysis and Limitations

Let:
- $n$ = length of the incoming message
- $m$ = total number of characters in all keywords
- $z$ = total number of matches found

| Metric | Complexity | Reason |
| :--- | :--- | :--- |
| **Preprocessing Time** | $O(m)$ | Inserts all keywords into the Trie and builds failure links with BFS. |
| **Search Time** | $O(n + z)$ | Processes each character in amortized $O(1)$ time, plus $O(z)$ to output matches. |
| **Space Complexity** | $O(m)$ | Stores Trie nodes, character transitions, failure links, and output lists. |

**Limitations:**
- **Memory use:** Large keyword sets with large alphabets (such as full Unicode) need more memory for `children` dictionaries.
- **Static keyword list:** If you add or remove a keyword, you must rebuild the failure links.

---

## 4. How to Run

```bash
python3 aho_corasick.py
```
