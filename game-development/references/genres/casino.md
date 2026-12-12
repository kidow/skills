# Casino games — Probability and settlement

Model the rules with virtual points. Tabulate possible outcomes, ties, point distribution, and cancellation. Skip this guide for board games without chance-based settlement.

## First prototype

Enumerate all cases in a small model. Check that probabilities sum to one and compare the sum of probability times points with the simulated mean. State whether returns include the original points.

## Design decisions

Commit the result before presentation. Specify who receives leftover whole points after a tie and which result appears on reconnection.

## Verification

Test two players splitting five points, quitting during presentation, and retrying settlement. Reconcile total points before and after. Real-money features are outside this model.

Reference example from [Pagat on tied hands](https://www.pagat.com/poker/rules/ranking.html).
