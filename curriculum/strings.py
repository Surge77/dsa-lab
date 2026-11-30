"""Curriculum entries for string algorithms: KMP, the Z-function and rolling hashes."""

from curriculum.schema import Complexity, Topic

C = Complexity

STRING_TOPICS: list[Topic] = [
    # ------------------------------------------------------------------ KMP
    Topic(
        slug="kmp",
        name="KMP (prefix function)",
        family="Strings / matching",
        module="Strings.kmp",
        entry="kmp_search",
        mental_model=(
            "When a partial match fails, the part already matched is not wasted: its "
            "longest border (a prefix that is also a suffix) is still a match. The "
            "prefix function precomputes that border for every prefix of the pattern, "
            "so the text pointer never moves backwards."
        ),
        invariant=(
            "After reading text[i], k is the length of the longest prefix of the "
            "pattern that ends at i; pi[j] is the longest proper border of "
            "pattern[:j + 1]."
        ),
        complexity=C("O(n + m)", "O(n + m)", "O(n + m)", "O(m)"),
        use_when=(
            "Exact pattern search with a worst-case guarantee, counting occurrences, "
            "or questions about a string's periods and borders (shortest repeating "
            "unit, longest happy prefix)."
        ),
        avoid_when=(
            "One-off searches in short strings (str.find is simpler), or many patterns "
            "at once (Aho-Corasick or a trie)."
        ),
        pitfalls=[
            "The fallback is k = pi[k - 1], not k = 0 and not k = pi[k]; resetting to "
            "0 misses matches such as 'aab' in 'aaab'.",
            "The fallback is a while loop, not an if: several borders may need trying.",
            "After a full match, continue from k = pi[m - 1] to find overlapping "
            "matches; resetting to 0 loses them.",
            "pi[0] is always 0: the border must be proper, shorter than the prefix.",
        ],
        see_also=["z_function", "rolling_hash", "trie", "sublist_search"],
        interview=[
            "Find the Index of the First Occurrence in a String (LC 28)",
            "Repeated Substring Pattern (LC 459)",
            "Longest Happy Prefix (LC 1392)",
            "Shortest Palindrome (LC 214)",
        ],
    ),
    # ----------------------------------------------------------- Z-function
    Topic(
        slug="z_function",
        name="Z-function",
        family="Strings / matching",
        module="Strings.z_function",
        entry="z_function",
        mental_model=(
            "z[i] is how far s[i:] agrees with s itself. Keep the rightmost window that "
            "is known to copy a prefix; inside it, the answer at i is already known "
            "from the mirrored position i - left, so only characters past the window's "
            "right edge are ever compared."
        ),
        invariant=(
            "s[left:right] == s[0:right - left], and right is the furthest end of any "
            "such window found so far."
        ),
        complexity=C("O(n)", "O(n)", "O(n)", "O(n)"),
        use_when=(
            "Pattern search via pattern + separator + text, counting how often each "
            "prefix occurs, or string periodicity."
        ),
        avoid_when=(
            "You need matches streamed while reading the text (KMP works online; the "
            "Z-function needs the whole concatenation)."
        ),
        pitfalls=[
            "Start z[i] at min(right - i, z[i - left]), not at z[i - left]: the copy is "
            "only guaranteed up to `right`.",
            "Without a separator that occurs in neither string, a match can run from "
            "the pattern into the text and report z-values above len(pattern).",
            "z[0] is conventionally len(s) (or left 0); be consistent, it is never "
            "used by the scan itself.",
        ],
        see_also=["kmp", "rolling_hash"],
        interview=[
            "Sum of Scores of Built Strings (LC 2223)",
            "Find the Index of the First Occurrence in a String (LC 28)",
            "Minimum Time to Revert Word to Initial State II (LC 3031)",
        ],
    ),
    # --------------------------------------------------------- rolling hash
    Topic(
        slug="rolling_hash",
        name="Rolling hash (Rabin-Karp)",
        family="Strings / hashing",
        module="Strings.rolling_hash",
        entry="RollingHash",
        mental_model=(
            "Read a string as a number in base B, mod a large prime. Prefix hashes let "
            "you subtract off the part before a substring, so any substring's hash "
            "costs O(1), and comparing two substrings is comparing two integers."
        ),
        invariant=(
            "prefix[i] = hash(s[:i]) and power[i] = B**i mod p, so "
            "hash(s[l:r]) = prefix[r] - prefix[l] * power[r - l] mod p."
        ),
        complexity=C("O(n) build", "O(1) per hash", "O(n + m) Rabin-Karp", "O(n)"),
        use_when=(
            "Many substring equality checks: longest duplicate substring with binary "
            "search, counting distinct substrings of one length, 2-D pattern search."
        ),
        avoid_when=(
            "A wrong answer is unacceptable and you cannot verify hash hits (use KMP or "
            "the Z-function), or the input is adversarial against a fixed base."
        ),
        pitfalls=[
            "Python's % is always non-negative, but in C++ or Java the subtraction can "
            "go negative: add the modulus before reducing.",
            "A small modulus such as 10**9 + 7 collides after about 10**5 substrings "
            "(birthday bound). Use a 61-bit prime or two moduli.",
            "Mapping 'a' to 0 makes 'a' and 'aa' hash the same; map characters to "
            "1..alphabet or use ord().",
            "Rabin-Karp must confirm each hash hit by comparing characters, or a "
            "collision returns a false match.",
        ],
        see_also=["kmp", "z_function", "hashmap"],
        interview=[
            "Longest Duplicate Substring (LC 1044)",
            "Repeated DNA Sequences (LC 187)",
            "Distinct Echo Substrings (LC 1316)",
            "Longest Common Subpath (LC 1923)",
        ],
    ),
]
