# Long Answer Questions

Q1. Explain greedy strategy fundamentals with one correctness intuition.
A1. Greedy strategy chooses the best immediate option at each step and never revises past choices. It is correct only when local optimal choices can be extended to a global optimum. Proofs usually use exchange arguments or cut-style safety arguments.
Q2. Analyze when greedy methods are preferred over dynamic programming.
A2. Greedy methods are preferred when correctness is provable and speed simplicity is important. They avoid large state tables and often run faster in practice. If proof fails, DP is safer for exact optimality.
Q3. Give a worked mini example showing greedy success.
A3. In activity selection, sorting by finish time and repeatedly taking the next compatible activity gives maximum count. Choosing early finish leaves maximum room for future selections. This is a canonical greedy-success case.
Q4. Discuss one risk of greedy design and one mitigation.
A4. The major risk is trusting intuition without proof and getting suboptimal output. Mitigation is constructing counterexamples and proving greedy-choice safety before implementation. If safety fails, switch to DP or search-based methods.
Q5. Compare greedy paradigm with brute-force optimization.
A5. Brute force explores all combinations and is exact but expensive. Greedy is much faster but depends on structural properties for correctness. In practice, greedy is chosen only when those properties are verified.
Q6. Explain activity selection algorithm step by step.
A6. Sort activities by increasing finish time, select the first activity, then repeatedly choose the next activity whose start time is not earlier than the finish of last chosen. Continue until all activities are scanned. The selected set is compatible and maximum in cardinality.
Q7. Analyze complexity and practical behavior of activity selection.
A7. Sorting dominates runtime, while selection pass is linear. The method is efficient and scales well for large interval sets. Practical performance is strong because logic is simple and branch behavior is predictable.
Q8. Trace activity selection on a small interval set.
A8. If sorted intervals finish at times 2, 4, 5, 7 with starts allowing compatibility at 1,3,5,6, selecting earliest finish first yields a maximal non-overlapping subset. Each choice is based on current finish boundary. The process is deterministic after sorting.
Q9. Discuss limitations of activity selection model.
A9. It optimizes number of activities, not total profit or weight. If activities have different values, weighted interval scheduling is needed. Thus objective definition matters before applying this greedy method.
Q10. Compare finish-time rule with start-time rule in scheduling.
A10. Finish-time ordering is provably optimal for maximum count in unweighted case. Start-time ordering can block later opportunities and reduce total selected activities. Hence start-time greedy is generally unsafe for this objective.
Q11. Explain greedy-choice property and its proof role.
A11. Greedy-choice property states that at least one optimal solution begins with the greedy choice. Once this is established, remaining subproblem can be solved similarly. This property is central to correctness proofs of greedy algorithms.
Q12. Analyze exchange argument technique for greedy correctness.
A12. Exchange argument replaces a choice in an optimal solution with the greedy choice without worsening objective value. Repeating this alignment shows greedy can lead to optimality. It converts intuitive choice into formal proof.
Q13. Discuss a case where greedy-choice property fails.
A13. In 0/1 knapsack, a locally best ratio item may block a better combination of other items. The first greedy choice is not always in some optimal solution. Therefore greedy-choice property does not hold there.
Q14. Explain why greedy-choice property is not enough alone.
A14. Even with a safe first choice, problem structure must still support recursively optimal continuation. Optimal substructure is needed to complete the argument. Both conditions typically appear together in proofs.
Q15. Compare proof burden in greedy and DP approaches.
A15. Greedy needs a structural correctness proof for each specific strategy. DP requires valid state and recurrence definitions but less risky local-choice assumptions. Greedy proof burden is narrower but often more delicate.
Q16. Explain optimal substructure in Unit 3 optimization problems.
A16. Optimal substructure means solving a whole problem optimally requires solving parts optimally. This enables recursive decomposition in greedy and DP formulations. It is the mathematical basis for recurrence design.
Q17. Analyze difference between optimal substructure and overlap.
A17. Optimal substructure concerns correctness of decomposition. Overlap concerns efficiency, where same subproblems reappear repeatedly. DP typically needs both for strong benefit.
Q18. Give one example of optimal substructure from shortest path concept.
A18. If a shortest path from source to target goes through an intermediate vertex, prefix to that vertex must also be shortest. Otherwise replacing it with a shorter prefix yields an even shorter full path. This proves substructure.
Q19. Discuss one misconception about optimal substructure.
A19. A common misconception is that optimal substructure automatically implies greedy correctness. It does not; many such problems still require DP because local choices can conflict. Additional greedy-choice validity is necessary.
Q20. Compare optimal substructure usage in greedy and DP.
A20. Greedy uses it along with safe local choice to justify irreversible decisions. DP uses it to build recurrence among states and compute exact values. The same property supports different algorithmic paradigms.
Q21. Explain fractional knapsack algorithm with ratio ordering.
A21. Compute value-to-weight ratio for each item, sort items by descending ratio, then take each item fully while capacity allows. If remaining capacity is partial, take a fraction of next item. This greedy rule yields optimal value for divisible items.
Q22. Analyze why ratio-based greedy is optimal in fractional knapsack.
A22. Replacing any taken lower-ratio weight with higher-ratio weight increases total value. Therefore optimal solutions must prioritize higher ratios first. This exchange reasoning proves correctness.
Q23. Trace fractional knapsack on a mini dataset.
A23. With capacity 50 and items (value,weight): (60,10), (100,20), (120,30), ratios are 6,5,4. Take first two fully (weight 30) and then 20 weight from third for partial value. Total value becomes 240.
Q24. Discuss practical limitation of fractional knapsack model.
A24. It assumes divisibility, which many real items do not satisfy. For indivisible goods, ratio-greedy can become suboptimal. In such cases 0/1 knapsack DP is required for exactness.
Q25. Compare fractional and 0/1 knapsack in method choice.
A25. Fractional version is solved optimally by greedy ratio ordering. 0/1 version requires combinational reasoning and is typically solved by DP for exact result. The key difference is divisibility of items.
Q26. Explain minimum spanning tree concept and objective.
A26. An MST is a subset of edges connecting all vertices with minimum possible total weight and no cycles. It ensures full connectivity using exactly n-1 edges for n vertices. Objective is global connection cost minimization.
Q27. Analyze why MST is different from shortest path concept.
A27. MST minimizes total network construction cost, not travel distance between a specific pair. Shortest path minimizes route cost for one source-target or source-all targets. These objectives are distinct and can produce different edge sets.
Q28. Discuss cut property intuition in MST proofs.
A28. For any valid cut, the lightest crossing edge can safely belong to an MST. Adding it cannot increase optimal total cost relative to alternatives. This underlies correctness of both Kruskal and Prim strategies.
Q29. Give one mini example of MST interpretation.
A29. In a four-node weighted graph, selecting three non-cycling light edges that connect all nodes forms a tree. If total is minimum among all spanning trees, it is MST. This models least-cost infrastructure layout.
Q30. Compare MST use cases and limitations.
A30. MST is excellent for backbone design, wiring, and clustering foundations. It does not enforce constraints like maximum path delay between specific nodes. Additional constraints may require different optimization models.
Q31. Explain Kruskal algorithm with DSU integration.
A31. Kruskal sorts all edges by weight and scans from smallest to largest. For each edge, DSU checks whether endpoints are in different components; if yes, edge is accepted and components are merged. Process stops after n-1 accepted edges.
Q32. Analyze complexity drivers in Kruskal algorithm.
A32. Edge sorting is the dominant step for large graphs. DSU operations are very efficient with path compression and rank heuristics. Overall behavior is strong on sparse graphs with edge-list representation.
Q33. Trace one Kruskal run on a tiny graph.
A33. Sort edges, accept the smallest edge, then continue accepting edges that connect different components. Reject any edge whose endpoints already share representative, because it forms a cycle. Continue until spanning tree size is reached.
Q34. Discuss implementation pitfalls in Kruskal.
A34. Common issues include incorrect DSU initialization and union without representative lookup. Another issue is stopping condition errors before n-1 edges. Structured testing on disconnected and connected graphs prevents these bugs.
Q35. Compare Kruskal and Prim selection behavior.
A35. Kruskal chooses globally light edges across all components and gradually merges forests. Prim grows one connected tree from a start vertex through cheapest frontier edges. Kruskal is edge-centric; Prim is frontier-vertex-centric.
Q36. Explain Prim algorithm using key values.
A36. Prim starts from one vertex, marks it in tree, and assigns key values to reachable outside vertices. Repeatedly extract vertex with minimum key and relax neighboring edge keys. Parent pointers define final MST edges.
Q37. Analyze data-structure impact on Prim performance.
A37. Priority queue significantly accelerates repeated minimum-key extraction. With adjacency lists and heap, performance is strong for many graph sizes. Poor key-update handling can negate these benefits.
Q38. Trace Prim on a small weighted graph conceptually.
A38. Start at vertex A, pick cheapest edge to include next vertex, then update frontier keys using newly added vertex edges. Repeat selecting minimum key among frontier. Resulting parent links form MST.
Q39. Discuss one limitation and one mitigation for Prim implementation.
A39. Limitation is handling stale heap entries and inconsistent visited states. Mitigation is verifying visited status at extraction and processing only valid current keys. This keeps correctness while allowing simple heap operations.
Q40. Compare Prim suitability on dense versus sparse graphs.
A40. Prim with matrix can be convenient on dense graphs where edge presence is high. On sparse graphs, adjacency-list plus heap is typically better. Representation choice should match graph density.
Q41. Explain shortest path concept at a high level.
A41. Shortest path concept seeks minimum total weight route under given graph assumptions. It can be single-source, single-pair, or all-pairs depending on requirement. Correctness depends on edge-weight conditions and algorithm used.
Q42. Analyze role of edge-weight assumptions in shortest path methods.
A42. Some methods require nonnegative weights for safe greedy settling of vertices. Others allow negative edges with repeated relaxation logic. Choosing algorithm without checking assumptions can produce wrong results.
Q43. Discuss relaxation as core mechanism in shortest path computation.
A43. Relaxation checks whether a path through one edge improves known distance estimate. Repeating this process propagates better estimates through graph. Final state is reached when no edge can improve estimates.
Q44. Give one practical application scenario for shortest path concept.
A44. Delivery routing systems compute minimum travel-time paths between depots and customers. Edge weights represent travel time or cost. Efficient shortest-path computation improves service quality and fuel usage.
Q45. Compare shortest path objective with MST objective.
A45. Shortest path optimizes route cost relative to source-target relation. MST optimizes total connection cost for full graph coverage. Neither objective automatically implies the other.
Q46. Explain dynamic programming principles in Unit 3.
A46. DP defines states, transitions, and base cases to compute optimal values systematically. It reuses previously solved subproblems to avoid exponential recomputation. Correct state design is the most critical step.
Q47. Analyze top-down memoization versus bottom-up tabulation.
A47. Memoization computes only visited states and keeps recursive style. Tabulation fills states iteratively in dependency order and avoids recursion stack. Choice depends on sparsity of visited states and implementation preference.
Q48. Discuss common DP design mistakes and prevention.
A48. Frequent mistakes include incomplete state dimensions, wrong transition logic, and incorrect base initialization. Prevention involves writing state meaning formally and validating transitions on tiny examples. Boundary tests are essential.
Q49. Explain time-space trade-off in DP solutions.
A49. Full DP tables can consume high memory but simplify reconstruction and debugging. Space optimization can reduce memory by storing only recent layers when transitions permit. This trade-off should be evaluated per recurrence.
Q50. Compare DP and greedy on correctness guarantees.
A50. DP gives exact optimality when recurrence and bases are correct. Greedy is exact only under additional structural proof conditions. Therefore DP is broader but often heavier in computation.
Q51. Explain overlapping subproblems with recursion-tree perspective.
A51. In naive recursion, the same state appears along multiple branches, causing repeated computation. Recursion trees show these duplicate nodes clearly. DP removes this redundancy by caching each state once.
Q52. Analyze when overlap is weak and DP gains are limited.
A52. If most recursive states are unique, caching provides little time reduction. In such cases DP overhead may not be justified. State-density analysis helps decide approach.
Q53. Give one example of overlap from LCS or knapsack.
A53. In LCS, many prefix-pair states are revisited from different branch paths. In 0/1 knapsack, same (item index, capacity) can recur repeatedly. DP computes each such state once.
Q54. Discuss memory concerns while exploiting overlaps.
A54. Caching all states may require large memory for high-dimensional DP. Compression or sparse memo maps can reduce this cost. Balance between time gain and memory budget is important.
Q55. Compare overlap handling in memoization and tabulation.
A55. Memoization naturally avoids unvisited states but uses recursion overhead. Tabulation may compute extra states yet can be faster in iterative environments. Both eliminate repeated work for visited states.
Q56. Explain memoization workflow with state cache.
A56. Define recursive function over state variables, check cache before solving, and store computed result. Base cases return immediate answers. This turns exponential recursive trees into polynomial state evaluation.
Q57. Analyze benefits of memoization for complex transitions.
A57. Memoization keeps transition expression close to mathematical recurrence, improving readability. It is useful when dependency graph is irregular or sparse. Debugging can be easier with explicit recursive semantics.
Q58. Discuss memoization pitfalls in implementation.
A58. Common pitfalls include mutable cache keys, missing dimensions, and not clearing cache across test cases. Deep recursion may also cause stack limits. Defensive coding and iterative fallback mitigate issues.
Q59. Compare memoization with pure recursion.
A59. Pure recursion recomputes repeated states and often becomes exponential. Memoization stores solved states and avoids duplication, yielding major speedup. The logical structure remains similar.
Q60. Provide one use case where memoization is natural.
A60. Top-down LCS and matrix-chain cost recurrences map naturally to memoized recursion. Only needed states are computed. This can be efficient for constrained query subsets.
Q61. Explain tabulation workflow in DP.
A61. Tabulation initializes base rows/columns and fills table in an order that respects dependencies. Each cell is computed from already available predecessor cells. Final answer is read from designated target cell.
Q62. Analyze loop-order importance in tabulation.
A62. Wrong loop order can reference uncomputed states and produce incorrect values. Dependency-aware ordering ensures each transition has valid inputs. Verifying dependency direction is mandatory.
Q63. Discuss one advantage of tabulation over memoization.
A63. Tabulation avoids recursion stack and can have better constant performance in iterative languages. Memory layout can be contiguous and cache-friendly. It is often preferred in production implementations.
Q64. Discuss one limitation of tabulation.
A64. It may compute all states even when many are irrelevant to final answer. This can waste time and memory for sparse reachable state spaces. Memoization can outperform in such cases.
Q65. Compare tabulation and memoization for teaching and deployment.
A65. Memoization emphasizes recurrence intuition and is good for conceptual learning. Tabulation emphasizes dependency planning and iterative control, often preferred in deployment. Both should be mastered for flexible problem-solving.
Q66. Explain 0/1 knapsack DP state and transition.
A66. State commonly uses first i items and capacity w. Transition is max of excluding item i or including it if weight allows. Base states with zero items or zero capacity are zero value.
Q67. Analyze complexity and scalability concerns in 0/1 knapsack DP.
A67. Table size scales with item count and capacity, which can be large in practical instances. Runtime follows same state count with constant transition work. Capacity scaling often dominates memory use.
Q68. Trace a small 0/1 knapsack DP example.
A68. With capacity 5 and items (w,v): (2,3), (3,4), table fills by include/exclude comparisons. Best value at final state is obtained by combining compatible items. Traceback reveals chosen item set.
Q69. Discuss one-dimensional optimization for knapsack DP.
A69. Space can be reduced by using one capacity array updated in descending capacity order. Descending order prevents reusing same item multiple times in one iteration. Incorrect order breaks 0/1 constraint.
Q70. Compare 0/1 knapsack DP and fractional knapsack greedy.
A70. 0/1 DP handles indivisible items exactly with combinational evaluation. Fractional greedy is simpler but valid only when splitting is allowed. The problem model dictates the correct method.
Q71. Explain matrix chain multiplication DP formulation.
A71. State represents minimum multiplication cost for matrix interval i to j. Transition tries every split k between i and j and adds left cost, right cost, and scalar multiplication cost. Minimum over all k is stored.
Q72. Analyze why parenthesization changes cost.
A72. Matrix multiplication is associative but not cost-invariant under different grouping. Intermediate matrix dimensions affect scalar multiplication counts. DP finds globally cheapest grouping.
Q73. Trace interval-length-based filling in matrix-chain DP.
A73. Initialize single-matrix intervals with zero cost. Fill intervals by increasing length so shorter subinterval costs are already known. This guarantees valid transition inputs.
Q74. Discuss reconstruction of optimal parenthesization.
A74. Store best split index for each interval during DP filling. Backtracking split table recursively prints parenthesization order. This gives both minimum cost and execution structure.
Q75. Compare matrix-chain DP with naive left-to-right multiplication.
A75. Naive fixed order may be far from optimal in scalar operations. DP explores all splits systematically and guarantees minimum cost. Benefit increases with chain length and dimension variation.
Q76. Explain LCS DP recurrence and state meaning.
A76. State dp(i,j) denotes LCS length of first i characters of one string and first j of the other. If current characters match, add one to diagonal predecessor; otherwise take max of left and top. Base row and column are zero.
Q77. Analyze time-space behavior of LCS DP.
A77. Runtime and memory scale with product of string lengths in standard table form. Space can be reduced for length-only output using rolling rows. Full table is needed for straightforward sequence reconstruction.
Q78. Trace LCS DP on two short strings.
A78. For strings ABC and ACB, table updates on matches of A, then decisions between B and C mismatches. Final cell gives LCS length two. Backtracking can produce AB or AC depending on tie choices.
Q79. Discuss common LCS implementation errors.
A79. Errors include wrong index offsets and confusing substring with subsequence logic. Another issue is incorrect tie handling during reconstruction. Careful index mapping and unit tests prevent these problems.
Q80. Compare LCS DP with edit-distance style DP purpose.
A80. LCS maximizes common subsequence length, while edit distance minimizes transformation operations. Both use table-based prefix states but objective and transitions differ. Choosing correct model depends on task goal.
Q81. Explain assembly line scheduling DP states and transitions.
A81. Two state arrays track minimum time to reach each station on line one and line two. Transition at each station chooses staying on same line or switching from other line with transfer cost. Entry and exit times are included in final answer.
Q82. Analyze significance of transfer costs in assembly line DP.
A82. Transfer costs can make staying on a slower local line preferable over switching. DP evaluates both choices at every station to preserve global optimality. Ignoring transfer terms gives incorrect schedule.
Q83. Trace a conceptual two-station assembly line decision.
A83. At station two on line one, compare cost of coming from line one directly versus coming from line two plus transfer. Choose smaller value and store predecessor line. Repeat similarly for line two state.
Q84. Discuss implementation pitfalls in assembly line DP.
A84. Pitfalls include missing entry or exit terms and wrong station indexing. Another issue is not storing predecessor choices for path reconstruction. Clear table definitions and small-case testing help avoid mistakes.
Q85. Compare assembly line DP with greedy local station choice.
A85. Greedy local choice can fail because switching now affects future costs. DP evaluates cumulative effects across all stations. Hence DP is required for guaranteed minimum total time.
Q86. Explain coin change DP for minimum coins objective.
A86. State for each amount stores minimum coins needed. Transition checks all denominations and chooses one plus minimum of reachable smaller amount. Base amount zero is initialized to zero coins.
Q87. Analyze effect of denomination set on DP outcome.
A87. Some coin systems allow greedy optimality, but many do not. DP remains correct regardless of denomination pattern as long as transitions are complete. It is robust for arbitrary coin sets.
Q88. Trace minimum-coin DP on a small amount.
A88. For amount 6 and coins 1,3,4, DP checks predecessors amount-coin for each coin and chooses best. It finds two coins (3+3) instead of greedy 4+1+1. This shows DP advantage.
Q89. Discuss handling unreachable amounts in coin change DP.
A89. Initialize unreachable states with a large sentinel value and update only from reachable predecessors. Final sentinel indicates no solution. Proper initialization prevents false minima.
Q90. Compare minimum-coin DP with counting-ways DP.
A90. Minimum-coin DP optimizes least number of coins, while counting-ways DP counts combinations. Transitions and loop orders differ by objective. Mixing formulations causes incorrect interpretation.
Q91. Explain shortest-path concept link with DP-style reasoning.
A91. Shortest-path relaxation resembles DP transitions over graph states where better predecessor paths improve current state values. Repeated relaxation drives convergence to optimal distances under suitable assumptions. This reveals a dynamic-programming flavor in path optimization.
Q92. Analyze greedy MST methods versus DP methods in Unit 3.
A92. MST methods exploit cut property and do not require large DP tables. DP methods are used when choices interact globally and local commitments are unsafe. Paradigm choice follows proof structure of the problem.
Q93. Discuss strategy to choose between greedy and DP in exam questions.
A93. First test whether a safe local-choice proof is available. If not, define state, recurrence, and overlap evidence for DP. This decision framework avoids incorrect method selection.
Q94. Compare Kruskal and Prim in terms of proof style and execution order.
A94. Both rely on cut-based safety but choose edges in different orders. Kruskal follows globally sorted edges; Prim follows growing frontier keys. Their correctness rationale is related but operational behavior differs.
Q95. Summarize how Unit 3 builds from greedy to dynamic programming.
A95. Early topics show fast local-choice methods with structural proofs. Later topics introduce state-based exact optimization when local choices are insufficient. Together they provide a complete toolkit for combinational optimization problems.
Q96. Explain one integrated workflow for solving a new optimization problem.
A96. Start by modeling objective and constraints clearly. Test greedy candidate with counterexamples and proof attempts; if unsafe, formulate DP states and transitions. Validate on small instances before scaling.
Q97. Analyze trade-off among correctness proof effort, runtime, and memory in Unit 3 methods.
A97. Greedy often minimizes runtime and memory but may require delicate correctness proof. DP is usually easier to justify once recurrence is right but consumes more resources. Engineering choice balances these factors against requirement strictness.
Q98. Discuss why implementation details matter even after correct algorithm choice.
A98. Boundary conditions, initialization, and data-structure handling can break otherwise correct theory. Performance can also collapse with poor practical choices. Careful coding and test coverage are essential for reliable outcomes.
Q99. Compare memoization and tabulation as final answer quality for 5-mark responses.
A99. A strong answer should define state meaning, transition, base cases, and complexity for both styles. It should also mention when each style is preferable. This demonstrates conceptual and practical understanding.
Q100. Provide a concise final synthesis of Unit 3 algorithmic themes.
A100. Unit 3 emphasizes choosing the right paradigm from problem structure: greedy for safe local choices, MST methods for cut-safe edge growth, and DP for overlapping subproblems with optimal substructure. Mastery requires both proof thinking and careful implementation. This blend leads to correct and efficient optimization solutions.
