"""
Case Study No. 28: Customer Support Keyword Matcher
Algorithm: Aho-Corasick Multi-Pattern Matching (Trie + Failure Links)
Author: Manthan Bhosale (150096724125)
"""

from collections import deque
import time


class TrieNode:
    """Represents a single node in the Aho-Corasick Trie."""

    def __init__(self):
        self.children = {}   # Maps character -> child TrieNode
        self.fail = None     # Failure link: longest proper suffix in the Trie
        self.output = []     # Keywords that end at this node


class AhoCorasick:
    """Multi-pattern matcher using a Trie with failure links."""

    def __init__(self, keywords):
        self.root = TrieNode()

        # Step 1: Insert all keywords into the Trie
        for word in keywords:
            if word:  # Ignore empty strings
                self._insert(word)

        # Step 2: Build failure links using Breadth-First Search (BFS)
        self._build_failure_links()

    def _insert(self, word):
        """Inserts a single keyword into the Trie."""
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.output.append(word)

    def _build_failure_links(self):
        """Computes failure links and merges outputs level by level."""
        queue = deque()

        # Depth-1 nodes always fail back to the root
        for child in self.root.children.values():
            child.fail = self.root
            queue.append(child)

        # BFS to set failure links for deeper nodes
        while queue:
            current = queue.popleft()

            for ch, child in current.children.items():
                # Follow parent's failure link until we find a node with child 'ch'
                fallback = current.fail
                while fallback is not None and ch not in fallback.children:
                    fallback = fallback.fail

                child.fail = fallback.children[ch] if fallback else self.root

                # Inherit any keyword matches from the failure node (for overlapping matches)
                child.output = child.output + child.fail.output
                queue.append(child)

    def search(self, text):
        """
        Scans the text in a single pass.
        Returns a list of (keyword, start_index) tuples.
        """
        node = self.root
        matches = []

        for index, ch in enumerate(text):
            # Follow failure links on mismatch
            while node is not self.root and ch not in node.children:
                node = node.fail

            # Advance if the character matches
            if ch in node.children:
                node = node.children[ch]

            # Record all keywords ending at this position
            for keyword in node.output:
                start_index = index - len(keyword) + 1
                matches.append((keyword, start_index))

        return matches


# ---------------------------------------------------------------------------
# Test Cases: Normal, Boundary, and Large Input
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    print("=== 1. Normal Case (Customer Support Message) ===")
    keywords = ["refund", "cancel", "urgent", "crash", "error"]
    message = "urgent: app crash on login, need refund or cancel"
    matcher = AhoCorasick(keywords)
    print("Message :", message)
    print("Keywords:", keywords)
    print("Matches :", matcher.search(message))

    print("\n=== 2. Boundary Cases ===")
    print("Empty message :", matcher.search(""))
    print("No matches    :", matcher.search("everything is working fine"))
    empty_matcher = AhoCorasick([])
    print("No keywords   :", empty_matcher.search("urgent refund"))

    print("\n=== 3. Large-Input Case ===")
    large_keywords = [f"kw{i}" for i in range(1000)]
    large_text = ("customer issue report kw42 and kw999 " * 3000)  # ~111,000 chars
    start = time.perf_counter()
    large_matcher = AhoCorasick(large_keywords)
    results = large_matcher.search(large_text)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"Text length: {len(large_text)} chars | Keywords: {len(large_keywords)}")
    print(f"Total matches found: {len(results)} | Time taken: {elapsed_ms:.2f} ms")
