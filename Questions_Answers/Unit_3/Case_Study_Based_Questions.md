# Case Study Based Questions

Q1. A university event portal must schedule maximum non-overlapping talks in one hall. Model the problem.
A1. Input is a set of talks with start and finish times. Output is the largest compatible subset with no overlap. Objective is maximize count of selected talks.
Q2. Choose one Unit 3 method for the event portal and justify.
A2. Use greedy activity selection with earliest-finish-time ordering. This rule is provably optimal for maximizing number of non-overlapping intervals. Implementation is simple after sorting.
Q3. Discuss complexity and operational trade-offs for this event case.
A3. Sorting dominates runtime and selection scan is linear. The approach is efficient for large daily schedules. Limitation is that it optimizes count, not weighted speaker priority.
Q4. Compare greedy activity selection with DP-based weighted scheduling in this scenario.
A4. Greedy is perfect when all talks are treated equally. If each talk has different value, weighted interval DP is needed for optimality. Method choice depends on objective function.
Q5. Identify one implementation risk and fix for event scheduling.
A5. Risk is incorrect compatibility check at boundary times. Fix by defining clear rule for end-equals-start compatibility and testing edge cases. This avoids accidental overlap acceptance.
Q6. A logistics company can split cargo items and wants maximum value under truck capacity. Define input/output.
A6. Input includes item weights, values, and truck capacity, with divisible loading allowed. Output is maximum total value and loaded fraction per item. This is fractional knapsack modeling.
Q7. Select a Unit 3 algorithm for this cargo case and justify.
A7. Use fractional knapsack greedy by descending value-to-weight ratio. Taking highest ratio first is optimal for divisible goods. It gives fast and exact value maximization.
Q8. Explain complexity and practical trade-off for the cargo approach.
A8. Sorting by ratio is the dominant step, while loading pass is linear. It is practical for large item lists. The method is invalid if business rules disallow splitting items.
Q9. Compare fractional greedy and 0/1 knapsack DP for cargo planning.
A9. Fractional greedy is optimal only with divisibility. For indivisible packages, DP is required for exact optimum. Requirement interpretation must be confirmed before implementation.
Q10. Give one risk and mitigation for cargo optimizer deployment.
A10. Risk is floating-point precision errors in ratio sorting and fractional value computation. Mitigation includes stable comparator, decimal-safe calculations, and tolerance-aware tests. This prevents rank inversion of near-equal ratios.
Q11. A telecom provider must connect city towers at minimum cable cost. Model the graph problem.
A11. Input is a connected weighted undirected graph where vertices are towers and edge weights are cable costs. Output is a minimum spanning tree connecting all towers. Objective is minimize total installation cost.
Q12. Choose an algorithm for telecom cable design and justify.
A12. Kruskal algorithm is suitable because edge list naturally matches available cost catalog. With DSU, cycle checks are efficient and correctness is guaranteed. It is especially practical for sparse regional links.
Q13. Discuss complexity and trade-offs in this telecom MST case.
A13. Edge sorting is the main cost and DSU operations are fast. Memory is manageable with edge-list representation. If graph is very dense, Prim with matrix or heap may be preferable.
Q14. Compare Kruskal and Prim for telecom planning.
A14. Kruskal is edge-centric and easy with global edge list. Prim grows from a start tower and can be efficient with adjacency structures. Both are correct; data representation decides convenience.
Q15. State one implementation risk and fix in telecom MST.
A15. Risk is accepting a cycle due to faulty DSU union/find logic. Fix by strict representative checks before every union and unit tests on known cycle graphs. This preserves tree validity.
Q16. A campus electrical grid expansion requires minimum wiring cost from existing station. Define the model.
A16. Model campus blocks as vertices and feasible wire links as weighted undirected edges. Output is a spanning tree with minimum total wire cost. Full campus connectivity is mandatory.
Q17. Select a Unit 3 method for campus grid expansion.
A17. Prim algorithm is effective when adjacency lists from local planning tools are available. It incrementally grows one connected component from a chosen start. Priority queue keeps edge choice efficient.
Q18. Explain complexity and practical concerns for Prim in this case.
A18. With heap and adjacency list, repeated key extraction and updates are efficient. Careful visited marking is necessary to avoid stale entries. Real plans also need validation for disconnected candidate data.
Q19. Compare Prim-based expansion with Kruskal-based expansion.
A19. Prim is convenient for growth from a known station and local frontier interpretation. Kruskal is convenient when all link bids are globally listed. Both produce MST; tooling preference guides choice.
Q20. Give one risk and mitigation for campus grid implementation.
A20. Risk is disconnected input graph causing incomplete spanning output. Mitigation is pre-check connectivity and report unreachable blocks before optimization. This avoids silent planning failures.
Q21. A delivery app must explain shortest route concept to operations team for route policy. Model the requirement.
A21. Input is a weighted road graph with source warehouse and destination zones. Output is minimum-cost route lengths and paths under accepted edge assumptions. Objective is route-cost minimization, not full-network cable minimization.
Q22. Choose a Unit 3 concept/method focus for this delivery policy case.
A22. Focus on shortest path concept using relaxation-based distance improvement. This concept guides algorithm choice depending on edge constraints. It provides clear operational meaning for route planning.
Q23. Discuss complexity and trade-off points in shortest path policy design.
A23. Different shortest-path algorithms have different assumptions and performance profiles. Fast methods may require nonnegative weights, while broader methods may cost more time. Policy must match data constraints first.
Q24. Compare shortest path concept with MST for delivery planning.
A24. Shortest path optimizes travel between specific nodes. MST optimizes total network connection cost and may not minimize any specific route. Delivery routing should prioritize shortest-path objective.
Q25. Mention one risk and fix while teaching shortest path policy.
A25. Risk is applying a method that violates edge-weight assumptions. Fix by documenting allowed weight types and validating graph data before algorithm execution. This prevents invalid route decisions.
Q26. A factory has two assembly lines with transfer times between stations. Define the computational model.
A26. Input includes station processing times, transfer times, entry times, and exit times for two lines. Output is minimum total production time and line choices per station. Objective is global completion-time minimization.
Q27. Choose one Unit 3 method for factory scheduling and justify.
A27. Use assembly-line dynamic programming. DP captures stay-versus-switch decisions at each station with cumulative costs. It guarantees optimal final schedule.
Q28. Explain trade-offs in the factory DP solution.
A28. DP gives exact answer with structured table and supports path reconstruction. Memory and indexing complexity are moderate but manageable. It is far more reliable than local greedy switching.
Q29. Compare assembly-line DP with greedy local station choice.
A29. Greedy local choice may ignore future transfer penalties and become suboptimal. DP evaluates both transitions at every stage considering downstream effect. Therefore DP is the correct exact method.
Q30. State one risk and mitigation for factory DP implementation.
A30. Risk is missing entry or exit terms in recurrence, giving underestimated times. Mitigation is explicit formula checks and verification against hand-worked small examples. This ensures complete cost accounting.
Q31. A fintech app recommends coins for payouts using custom denominations. Model the problem.
A31. Input is target amount and available coin denominations. Output is minimum number of coins or report of impossibility for exact amount. This is a coin-change optimization problem.
Q32. Choose a Unit 3 algorithm for coin recommendation and justify.
A32. Use coin change dynamic programming for minimum coins. It is exact even when greedy coin choice fails. It supports arbitrary denomination sets.
Q33. Discuss complexity and practical trade-offs for coin DP.
A33. Runtime and memory scale with target amount and denomination count. For very large targets, optimization or batching may be needed. Correctness benefit usually outweighs cost in financial settings.
Q34. Compare greedy coin choice and coin-change DP in this app.
A34. Greedy works for some canonical denominations but fails for many custom sets. DP always returns exact minimum when reachable. Hence DP is safer for configurable fintech products.
Q35. Mention one risk and mitigation for payout recommendation.
A35. Risk is improper initialization of unreachable states causing false minima. Mitigation is using large sentinel values and explicit reachability checks. This prevents incorrect recommendations.
Q36. A bioinformatics tool compares DNA strings for similarity. Define input/output.
A36. Input is two gene sequences as strings. Output is longest common subsequence length and optionally one valid LCS sequence. Objective is subsequence similarity measurement.
Q37. Select a Unit 3 method for DNA similarity and justify.
A37. LCS dynamic programming is appropriate because it captures optimal subsequence over prefixes exactly. It handles mismatches via max transitions and matches via diagonal growth. It is a standard, reliable approach.
Q38. Explain complexity and trade-offs for LCS DP tooling.
A38. Table size grows with product of sequence lengths, which can be large. Space optimization can reduce memory for length-only output. Full reconstruction requires additional backtracking data.
Q39. Compare LCS DP with naive recursive matching.
A39. Naive recursion repeats many subproblems and becomes exponentially slow. DP stores each prefix-pair state once and scales much better. Therefore DP is mandatory for practical sequence lengths.
Q40. Give one risk and mitigation for DNA LCS implementation.
A40. Risk is index offset bugs between string positions and DP indices. Mitigation includes strict indexing conventions and tests on tiny strings with known LCS. This avoids silent off-by-one errors.
Q41. A compute engine must choose matrix multiplication order for analytics jobs. Model this case.
A41. Input is dimension array of matrix chain products. Output is minimum scalar multiplication cost and optimal parenthesization. Objective is computation-cost minimization, not changing final product value.
Q42. Choose a Unit 3 method for matrix-order optimization.
A42. Use matrix chain multiplication dynamic programming. It evaluates all split points for each interval and stores minimum cost. This guarantees globally optimal multiplication order.
Q43. Discuss complexity and deployment trade-offs for matrix-chain DP.
A43. DP needs interval tables and nested loops over split points, which can be computationally heavy for very long chains. However, one-time optimization can greatly reduce repeated compute cost later. It is valuable in query planners and analytics engines.
Q44. Compare fixed left-to-right multiplication and DP parenthesization.
A44. Fixed order is simple but may produce much higher scalar cost. DP explores alternatives and finds minimum-cost order systematically. Cost difference can be substantial in real workloads.
Q45. Mention one risk and mitigation in matrix-chain implementation.
A45. Risk is incorrect interval boundary handling causing invalid costs. Mitigation is length-based filling order and validation against brute force on short chains. This confirms recurrence correctness.
Q46. A budget planning dashboard selects projects with limited funds and indivisible tasks. Model the optimization.
A46. Input is project costs, benefits, and total budget capacity. Output is maximum benefit subset without exceeding budget. Tasks are indivisible, so split selection is not allowed.
Q47. Choose one Unit 3 algorithm for budget planning and justify.
A47. Use 0/1 knapsack dynamic programming because project choices are indivisible. DP evaluates include/exclude transitions exactly under budget constraints. It returns guaranteed optimal benefit.
Q48. Explain complexity and trade-offs for budget DP in dashboard.
A48. Time and memory depend on project count and budget scale. This can be heavy for large budget granularity but provides exact strategic decisions. Space-optimized DP can reduce memory pressure.
Q49. Compare 0/1 knapsack DP and fractional greedy for budget selection.
A49. Fractional greedy allows splitting projects, which violates business rules for indivisible tasks. 0/1 DP respects indivisibility and yields exact optimum. Therefore DP is the correct model here.
Q50. State one implementation risk and mitigation for budget planner.
A50. Risk is using wrong update order in one-dimensional DP and accidentally reusing a project multiple times. Mitigation is descending-capacity updates and cross-checking with two-dimensional baseline on sample inputs. This preserves 0/1 correctness.
