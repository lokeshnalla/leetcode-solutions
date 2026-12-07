class Solution:

  def minimumBuckets(self, hamsters: str) -> int:
    s = list(hamsters)
    n = len(s)
    buckets = 0

    for i in range(n):
      if s[i] == 'H':
        # 1. Already fed by a bucket on the left
        if i > 0 and s[i - 1] == 'B':
          continue

        # 2. Greedily place a bucket on the right so it can potentially feed i + 2
        if i + 1 < n and s[i + 1] == '.':
          s[i + 1] = 'B'
          buckets += 1
        # 3. Otherwise, place it on the left
        elif i > 0 and s[i - 1] == '.':
          s[i - 1] = 'B'
          buckets += 1
        # 4. No adjacent space available
        else:
          return -1

    return buckets