"""Exhaust the row states for width 5, then for horizontally extensible width 7."""
from functools import cache


def classify(width, expansions):
    masks = range(1 << width)
    def expand(mask, repeats):
        digits = tuple((mask >> j) & 1 for j in range(width))
        return digits[:2] * (repeats+1) + digits[2:]

    rows = {(m,k): expand(m,k) for m in masks for k in expansions}
    @cache
    def colors(p,q,r):
        code = 0
        offset = 0
        for k in expansions:
            prev, cur, after = (rows[m,k] for m in (p,q,r))
            labels = [prev[j]+after[j]+cur[j-1]+cur[(j+1)%len(cur)]
                      for j in range(len(cur))]
            if 0 in labels or any(v == labels[j-1] for j,v in enumerate(labels)):
                return 0
            for v in labels:
                code |= 1 << (offset+v-1)
                offset += 4
        return code

    @cache
    def extend(p,q,old):
        return tuple((q,r,fresh) for r in masks if (fresh := colors(p,q,r))
                     and not old & fresh)

    states = frozenset((0,q,0) for q in masks)
    accepts = []
    for height in range(1,30):
        following = frozenset(t for s in states for t in extend(*s))
        accepts.append(any(r == 0 for q,r,labels in following))
        if following == states:
            return height, len(following), [i for i,x in enumerate(accepts,1) if not x]
        states = following
    raise AssertionError("no fixed point")


if __name__ == "__main__":
    a = classify(5, (0,))
    b = classify(7, (0,1,2))
    print("last height, states at fixed point, excluded heights:", a, b)
    assert a == (16,3460,[1,2,4,6,8])
    assert b == (18,31966,[1,2,4])
