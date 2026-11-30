from typing import Any

from Hash.hashmap import HashMap
from Linear.doubly_linked_list import DoublyNode


class KeyIndex(HashMap):
    """
    The repo's HashMap (separate chaining, resize at load factor 0.7), opened up to any
    hashable key.

    HashMap._hash walks a key character by character, so it only accepts strings. A cache
    is usually keyed by integers or tuples, so this subclass swaps in Python's hash() as
    the hash function. The buckets, the chaining and the rehash-on-resize are unchanged.
    """

    def _hash(self, key: Any) -> int:
        """
        Return the bucket index for `key`.

        Time: O(1) for numbers, O(len) for strings and tuples. Space: O(1).
        Raises TypeError if `key` is unhashable (a list, a dict).
        """
        return hash(key) % self.capacity


class CacheNode(DoublyNode):
    """
    A doubly linked list node that also remembers its key.

    The key is what makes eviction O(1): the least recently used node sits at the tail,
    and its key is the only way to find and delete its entry in the index.
    """

    def __init__(self, key: Any, value: Any) -> None:
        """Create an unlinked node holding `key` and `value`. O(1)."""
        super().__init__(value)
        self.key = key


class LRUCache:
    """
    A fixed-capacity cache that evicts the least recently used entry.

    Two structures, each doing the one thing it is good at:

    * the index (a HashMap) maps key -> node, so a lookup never scans the list;
    * a doubly linked list orders nodes by recency, most recent right after the head
      sentinel and least recent right before the tail sentinel, so moving a node to the
      front or dropping the last one rewires a fixed number of pointers.

    The repo's DoublyLinkedList is index-based (delete(i) walks to position i), which is
    O(n), so the cache keeps its own sentinel-bounded chain of CacheNode objects.

    Attributes:
        capacity (int): the maximum number of entries held at once.
    """

    def __init__(self, capacity: int) -> None:
        """
        Create an empty cache that holds at most `capacity` entries. O(1).

        Raises ValueError if `capacity` is not an integer of at least 1 (bool is rejected).
        """
        if isinstance(capacity, bool) or not isinstance(capacity, int):
            raise ValueError(f"capacity must be an integer, got {capacity!r}")
        if capacity < 1:
            raise ValueError(f"capacity must be at least 1, got {capacity}")
        self.capacity = capacity
        self._index = KeyIndex()
        # Sentinels: the list is never empty, so linking and unlinking need no None checks.
        self._head = CacheNode(None, None)
        self._tail = CacheNode(None, None)
        self._head.next = self._tail
        self._tail.prev = self._head

    def __len__(self) -> int:
        """Return the number of entries currently cached. O(1)."""
        return len(self._index)

    def __contains__(self, key: Any) -> bool:
        """
        Return True if `key` is cached. Does NOT count as a use, so recency is unchanged.

        O(1) average. Raises TypeError if `key` is unhashable.
        """
        return self._index.contains(key)

    def get(self, key: Any, default: Any = None) -> Any:
        """
        Return the value cached for `key` and mark it most recently used.

        A miss returns `default` and leaves the order untouched.
        O(1) average. Raises TypeError if `key` is unhashable.
        """
        if not self._index.contains(key):
            return default
        node = self._index.get(key)
        self._move_to_front(node)
        return node.value

    def put(self, key: Any, value: Any) -> tuple[Any, Any] | None:
        """
        Cache `value` under `key` and mark it most recently used.

        Updating an existing key never evicts. Inserting a new key into a full cache first
        evicts the least recently used entry.

        Returns the evicted (key, value) pair, or None if nothing was evicted.
        O(1) average. Raises TypeError if `key` is unhashable.
        """
        if self._index.contains(key):
            node = self._index.get(key)
            node.value = value
            self._move_to_front(node)
            return None

        evicted = None
        if len(self._index) == self.capacity:
            oldest = self._tail.prev
            self._unlink(oldest)
            self._index.remove(oldest.key)
            evicted = (oldest.key, oldest.value)

        node = CacheNode(key, value)
        self._push_front(node)
        self._index.put(key, node)
        return evicted

    def remove(self, key: Any) -> Any:
        """
        Delete `key` from the cache and return the value it held.

        O(1) average. Raises KeyError if `key` is not cached, TypeError if unhashable.
        """
        if not self._index.contains(key):
            raise KeyError(f"key {key!r} is not in the cache")
        node = self._index.get(key)
        self._unlink(node)
        self._index.remove(key)
        return node.value

    def keys(self) -> list[Any]:
        """
        Return every cached key, most recently used first and least recently used last.

        Does not change recency. O(n) time and space.
        """
        result = []
        node = self._head.next
        while node is not self._tail:
            result.append(node.key)
            node = node.next
        return result

    def _unlink(self, node: CacheNode) -> None:
        """Detach `node` from the recency list by joining its neighbours. O(1)."""
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = None
        node.next = None

    def _push_front(self, node: CacheNode) -> None:
        """Link a detached `node` right after the head sentinel (most recent). O(1)."""
        first = self._head.next
        node.prev = self._head
        node.next = first
        self._head.next = node
        first.prev = node

    def _move_to_front(self, node: CacheNode) -> None:
        """Mark a linked `node` as the most recently used entry. O(1)."""
        self._unlink(node)
        self._push_front(node)
