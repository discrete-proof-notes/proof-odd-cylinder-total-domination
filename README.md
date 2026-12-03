# Proper total dominating sets on cylinders of odd circumference

[Original question / 原题](https://combinatorialpress.com/jcmcc-articles/volume-129/from-princes-on-chessboards-to-proper-total-domination-in-graphs/)

For odd n≥5 and m≥6, the cylinder C_n □ P_m admits a set S whose open-neighborhood counts are positive and different at adjacent vertices, except for (n,m)=(5,6) and (5,8). This settles Problem 2.8 of Osborn and Zhang. Their Proposition 2.6 already handles heights 3 modulo 4. [Original article, §2](https://combinatorialpress.com/jcmcc-articles/volume-129/from-princes-on-chessboards-to-proper-total-domination-in-graphs/)

## Finite reduction

Write each horizontal ring of S as a binary row. For circumference five allow arbitrary five-bit rows. For every odd circumference n≥7 start with seven-bit rows, then replace their initial two-bit block ab by (ab)^(1+k), where n=7+2k. Use the same k for every row. It suffices to verify k=0,1,2 simultaneously for a base pattern to extend to every k. Indeed a vertical edge comparison involves at most three consecutive columns, and a horizontal comparison involves at most four. The four-column cyclic windows in the array of column vectors of the form (AB)^(1+k) CDEFG introduce no new window after k=2. A window lies inside the repeated strip, meets one end of it, or lies in the fixed five-column part. This reasoning includes the top and bottom boundary tests.

The cylinder may therefore have arbitrary height while its base rows take only 32 or 128 values. Given three expanded rows p,q,r, the count in the middle row at column j is

    l_j = p_j + r_j + q_(j−1) + q_(j+1),

with column indices cyclic. A triple is legal if every l_j is positive and adjacent entries differ. Consecutive legal triples must also assign different values in every column across their common horizontal rings. The finite state is (p,q,old), where old stores the labels of row p for each tested width. Add any next base row r for which (p,q,r) is legal at all tested widths and the new labels differ vertically from old. The new state is (q,r,new). Start with all (0,q,empty) and accept a height m if any state reached after m steps has last bit mask r=0, representing the empty row below the bottom. A zero bit mask is also permitted internally. This tests every possible pattern of the required kind by induction on the number of labeled rows. For width five there is no template restriction, so the two negative conclusions are exhaustive.

## Exact finite computation

| Base width | Actual widths required in the same state | First m with R_m=R_(m−1) | States at equality | Rejected positive heights |
|---|---|---:|---:|---|
| 5 | 5 | 16 | 3,460 | 1,2,4,6,8 |
| 7 | 7,9,11 | 18 | 31,966 | 1,2,4 |

Here R_m is the entire set of states, not its size. Equality of consecutive sets makes all future sets equal by the transition rule. The fixed sets both accept, hence the table covers every positive height. For width seven the positive results extend to all larger odd widths by the four-column argument. The table's negative entries for the template are not needed for widths above five. The accompanying Python program performs the integer and set computations from the displayed rule. AI-assisted proof for independent review.


## Reproduce

- `python batch4-cylinders-check.py`
