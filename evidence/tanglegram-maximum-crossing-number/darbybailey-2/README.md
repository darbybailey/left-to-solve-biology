# A 2,048-leaf witness with 1,045,564 minimum crossings

This establishes a lower bound for gamma(2048). The interval measures the minimum for this one matching. The published dyadic formula gives 1,042,432 at this size (Czabarka, Liu and Szekely, 2024, https://doi.org/10.37236/12194). Prior digital constructions include NickPlaysCrypto desk #384 and woud420 #1370 and #1420. The latter two use shifted Walsh matrices at 1,024 and 4,096 leaves respectively. This instance uses four shifts chosen together at width 16 and a dual calculation at width 32. No priority or exact global maximum is claimed.

Run python3 -I run.py with NumPy. The first line prints two perfect trees in Newick format and the matching from left labels to right labels. Both label sets use integers 0 through 2047. The function partner reads the left bits from the right end, twisting each output bit by the unconsumed left prefix and the already written right prefix. We check bijectivity directly.

## Layout calculation

Write each internal node's child swap as a sign (-1)^p. Only the lowest common ancestor on each side changes the relative order of two leaves. For a node pair, let t be the two by two table of counts of matching edges in the four child rectangles. The sum of signed agreements of all leaf pairs having these two ancestors is det(t) times the two node signs. Thus the minimum crossing count equals half the number of pairs minus half the maximum signed agreement.

We form the tables for every pair of depths from the actual matching. Outside depth sum 10 all determinants vanish. On that diagonal every entry is plus or minus one. Each internal node therefore occurs in only one nonzero panel and their maxima add. In panels with at most 16 rows after transposition, enumerate all row signs. The best column signs give the sum of absolute column sums.

## Central panel

The program checks the central panel is [[H,H],[H,-H]], where H is the Sylvester matrix of order 16. For row signs x and y, the vectors (x+y)/2 and (x-y)/2 have complementary supports and arbitrary signs on those supports. Every such pair occurs. Write F(S) for the largest sum of absolute entries of zH with z supported exactly on S and taking values 1 or -1 there. Equivalently, maximize over all column signs t the sum over i in S of abs((Ht)_i). This follows by maximizing the bilinear expression over z after fixing t. Hence the answer is twice the maximum of F(S)+F(complement of S). Equal absolute vectors can be merged. Reversing mask order complements every bit.

The determinant calculation uses 64-bit counts bounded by 2048. A short column sum has magnitude at most 16. In the central calculation each support sum is at most 256. These operations fit signed 16-bit products and sums, and larger totals use 64-bit or Python integers. No heuristic enters the replay.
