# Reconcile Agent · Who should review a duplicate order?

[Back to profile](../README.md) · [简体中文](reconcile-agent.zh-CN.md)

Order `O00053` appeared twice in the settlement file. Both amounts matched. The program sent it for review, and the evaluator marked that decision wrong. The same thing happened **11 times**.

## Checking the answer key

A fixed seed generated 600 synthetic point-of-sale transactions. The program matched a sale automatically only when one settlement row shared its order ID and amount, with no other row carrying that ID. Duplicate IDs and amount differences went to review. An absent ID counted as missing.

The generator duplicated 11 settlement rows but kept their original “match” labels. Correcting those labels to “review” changed the score from 569/600 to 580/600 **for the same decisions**. The algorithm stayed the same. It still matched 538 sales, referred 27 for review and marked 35 as missing.

## The remaining 20 cases

Order `O00029` became `X-O00029` in the settlement file. All 20 orders with changed IDs landed in the missing queue alongside 15 genuine omissions.

The next test would show reviewers possible matches after removing the prefix, with both original IDs visible. To measure false suggestions, the test also needs distinct orders with similar IDs, identical amounts and the same transaction date.
