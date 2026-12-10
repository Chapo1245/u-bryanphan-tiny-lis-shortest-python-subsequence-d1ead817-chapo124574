import glob, os
from bisect import bisect_left

# Tiny LIS: longest strictly increasing subsequence, O(n log n).
# One test file lives in /input; the answer goes to /output with the same id.
src = glob.glob("/input/*.in")[0]
nums = list(map(int, open(src).read().split()))
cases, pos, out = nums[0], 1, []
for _ in range(cases):
    size = nums[pos]
    pos += 1
    tails = []
    for v in nums[pos:pos + size]:
        # bisect_left keeps it strictly increasing: equal values replace, never extend.
        k = bisect_left(tails, v)
        tails[k:k + 1] = [v]
    pos += size
    out.append(str(len(tails)))
stem = os.path.basename(src)[:-3]
open(f"/output/{stem}.out", "w").write("\n".join(out) + "\n")
