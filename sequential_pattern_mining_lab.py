"""Frequent sequential pattern mining (a small GSP-style miner).

Given sequences of events (for example pages a student visits),
the miner finds ordered subsequences that appear in at least a
minimum fraction of sequences.  Patterns grow one event at a
time, and infrequent patterns are pruned early.
"""

from collections import Counter


def is_subsequence(pattern, sequence):
    """True if pattern appears in sequence in order (gaps allowed)."""
    iterator = iter(sequence)
    return all(any(event == wanted for event in iterator)
               for wanted in pattern)


def support(pattern, sequences):
    """Number of sequences containing the pattern as a subsequence."""
    return sum(1 for seq in sequences if is_subsequence(pattern, seq))


def mine_patterns(sequences, min_support=3, max_length=4):
    """Mine all frequent patterns up to max_length events.

    Returns a dict mapping pattern tuples to their support count.
    """
    events = sorted({event for seq in sequences for event in seq})
    frequent = {}
    current_level = [(event,) for event in events]
    length = 1
    while current_level and length <= max_length:
        survivors = []
        for pattern in current_level:
            count = support(pattern, sequences)
            if count >= min_support:
                frequent[pattern] = count
                survivors.append(pattern)
        # Extend each surviving pattern with every possible event.
        current_level = [pattern + (event,)
                         for pattern in survivors for event in events]
        length += 1
    return frequent


def top_patterns(frequent, min_length=2, limit=10):
    """Rank patterns by support, then by length."""
    ranked = sorted(
        ((p, c) for p, c in frequent.items() if len(p) >= min_length),
        key=lambda item: (item[1], len(item[0])),
        reverse=True,
    )
    return ranked[:limit]


def event_frequency(sequences):
    """How many sequences contain each single event."""
    counter = Counter()
    for seq in sequences:
        counter.update(set(seq))
    return counter


def demo_sequences():
    """Study journeys of ten students on a learning platform."""
    return [
        ["login", "video", "quiz", "video", "test", "certificate"],
        ["login", "notes", "video", "quiz", "test"],
        ["login", "video", "notes", "quiz", "forum", "test"],
        ["login", "quiz", "video", "quiz", "test", "certificate"],
        ["login", "video", "quiz", "notes", "test"],
        ["login", "notes", "quiz", "video", "test"],
        ["login", "video", "video", "quiz", "test", "certificate"],
        ["login", "forum", "video", "quiz", "test"],
        ["login", "video", "quiz", "quiz", "certificate"],
        ["login", "notes", "video", "forum", "quiz"],
    ]


def main():
    sequences = demo_sequences()
    print("Sequential Pattern Mining Lab")
    print("=" * 40)
    print(f"{len(sequences)} sequences, event reach:")
    for event, count in event_frequency(sequences).most_common():
        print(f"  {event:12s} in {count}/{len(sequences)} sequences")
    frequent = mine_patterns(sequences, min_support=4, max_length=4)
    print(f"\n{len(frequent)} frequent patterns (support >= 4)")
    print("\nTop ordered patterns:")
    for pattern, count in top_patterns(frequent):
        print(f"  {' -> '.join(pattern):45s} support {count}")
    longest = max(frequent, key=lambda p: (len(p), frequent[p]))
    print(f"\nLongest frequent journey: {' -> '.join(longest)} "
          f"(support {frequent[longest]})")


if __name__ == "__main__":
    main()
