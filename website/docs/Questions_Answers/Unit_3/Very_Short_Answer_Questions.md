# Very Short Answer Questions

Q1. What is a greedy algorithm?
A1. A greedy algorithm builds a solution by repeatedly taking the locally best available choice.
Q2. What is the main idea of a greedy algorithm?
A2. It commits to immediate best choices without revisiting earlier decisions.
Q3. What input suits a greedy algorithm?
A3. It suits problems where local choices lead to a globally optimal solution.
Q4. What is one advantage of a greedy algorithm?
A4. It is usually simple and fast to implement.
Q5. What is one limitation of a greedy algorithm?
A5. It may fail when local choices do not guarantee global optimality.
Q6. Give one simple example of a greedy algorithm.
A6. Activity selection with earliest finishing activity is a standard example.
Q7. When is a greedy algorithm preferred?
A7. It is preferred when correctness can be justified by greedy-choice proof.
Q8. What output property is expected from a greedy algorithm?
A8. It should produce a feasible and often optimal solution.
Q9. What common mistake occurs in greedy algorithms?
A9. A common mistake is using greedy choice without proving correctness.
Q10. Name one application of greedy algorithms.
A10. They are used in scheduling and spanning tree construction.
Q11. What is the greedy-choice property?
A11. It means an optimal solution can be built by making a locally optimal first choice.
Q12. What is the main idea of the greedy-choice property?
A12. Early local decisions can be fixed without losing global optimality.
Q13. What input suits greedy-choice property analysis?
A13. It suits optimization problems with exchange-style proof structure.
Q14. What is one advantage of greedy-choice property?
A14. It gives a clear proof path for greedy correctness.
Q15. What is one limitation of greedy-choice property?
A15. Some problems do not satisfy it, so greedy fails.
Q16. Give one simple example of greedy-choice property.
A16. In activity selection, choosing the earliest finishing activity can be shown safe.
Q17. When is greedy-choice property preferred?
A17. It is preferred while validating a greedy strategy formally.
Q18. What output property is expected with greedy-choice property?
A18. The algorithm can still reach an optimal final solution.
Q19. What common mistake occurs with greedy-choice property?
A19. A common mistake is assuming it holds without an exchange argument.
Q20. Name one application of greedy-choice property.
A20. It is used to justify fractional knapsack strategy.
Q21. What is optimal substructure?
A21. Optimal substructure means an optimal solution contains optimal solutions to subproblems.
Q22. What is the main idea of optimal substructure?
A22. Global optimality can be decomposed into smaller optimal decisions.
Q23. What input suits optimal substructure?
A23. It suits many greedy and dynamic programming problems.
Q24. What is one advantage of optimal substructure?
A24. It allows recursive or DP formulation.
Q25. What is one limitation of optimal substructure?
A25. It alone does not guarantee greedy correctness.
Q26. Give one simple example of optimal substructure.
A26. Shortest path prefixes are optimal for their subpaths.
Q27. When is optimal substructure preferred?
A27. It is preferred while deriving recurrence or proof structure.
Q28. What output property is expected from optimal substructure use?
A28. Combined subproblem solutions yield a globally optimal result.
Q29. What common mistake occurs with optimal substructure?
A29. A common mistake is confusing it with overlapping subproblems.
Q30. Name one application of optimal substructure.
A30. It is central in LCS and matrix-chain DP.
Q31. What is activity selection?
A31. Activity selection chooses the maximum number of non-overlapping activities.
Q32. What is the main idea of activity selection?
A32. Pick compatible activities in an order that maximizes total count.
Q33. What input suits activity selection?
A33. It suits intervals with start and finish times.
Q34. What is one advantage of activity selection greedy method?
A34. It gives an optimal solution efficiently.
Q35. What is one limitation of activity selection model?
A35. It optimizes count, not weighted profit.
Q36. Give one simple example of activity selection.
A36. Choosing meetings that do not overlap in a single room is activity selection.
Q37. When is activity selection preferred?
A37. It is preferred when all activities have equal value.
Q38. What output property is expected from activity selection?
A38. The selected set is compatible and maximum in size.
Q39. What common mistake occurs in activity selection?
A39. A common mistake is sorting by start time instead of finish time.
Q40. Name one application of activity selection.
A40. It is used in classroom, lab, and meeting-room scheduling.
Q41. What is the earliest-finish-time rule?
A41. It is the rule of choosing the compatible activity that finishes first.
Q42. What is the main idea of earliest-finish-time rule?
A42. Finishing early leaves maximum room for future activities.
Q43. What input suits earliest-finish-time rule?
A43. It suits unweighted interval scheduling.
Q44. What is one advantage of earliest-finish-time rule?
A44. It has a short and clean correctness proof.
Q45. What is one limitation of earliest-finish-time rule?
A45. It may not optimize weighted interval value.
Q46. Give one simple example of earliest-finish-time rule.
A46. From overlapping classes, choose the class ending earliest first.
Q47. When is earliest-finish-time rule preferred?
A47. It is preferred in maximum-cardinality interval selection.
Q48. What output property is expected from earliest-finish-time rule?
A48. It yields an optimal count of non-overlapping activities.
Q49. What common mistake occurs with earliest-finish-time rule?
A49. A common mistake is not checking compatibility before choosing next.
Q50. Name one application of earliest-finish-time rule.
A50. It is used in event-slot allocation systems.
Q51. What is fractional knapsack?
A51. Fractional knapsack allows taking fractional parts of items to maximize value.
Q52. What is the main idea of fractional knapsack?
A52. Pick items by highest value-to-weight ratio first.
Q53. What input suits fractional knapsack?
A53. It suits divisible goods under capacity constraint.
Q54. What is one advantage of fractional knapsack?
A54. The greedy ratio strategy is optimal and efficient.
Q55. What is one limitation of fractional knapsack?
A55. It does not apply directly to indivisible 0/1 items.
Q56. Give one simple example of fractional knapsack.
A56. Taking half of a high-ratio item when remaining capacity is limited.
Q57. When is fractional knapsack preferred?
A57. It is preferred when partial quantities are allowed.
Q58. What output property is expected from fractional knapsack?
A58. It returns maximum achievable value under capacity.
Q59. What common mistake occurs in fractional knapsack?
A59. A common mistake is sorting by value only instead of ratio.
Q60. Name one application of fractional knapsack.
A60. It is used in proportional resource allocation.
Q61. What is value-to-weight ratio?
A61. It is value per unit weight used to rank items in fractional knapsack.
Q62. What is the main idea of value-to-weight ratio?
A62. Higher ratio means more benefit per capacity consumed.
Q63. What input suits value-to-weight ratio ranking?
A63. It suits divisible-item optimization under weight limits.
Q64. What is one advantage of value-to-weight ratio ranking?
A64. It gives a direct greedy ordering criterion.
Q65. What is one limitation of value-to-weight ratio ranking?
A65. It is not sufficient for 0/1 knapsack optimality.
Q66. Give one simple example of value-to-weight ratio use.
A66. Item with value 30 and weight 10 has ratio 3.
Q67. When is value-to-weight ratio preferred?
A67. It is preferred while selecting items fractionally.
Q68. What output property is expected from ratio-based ordering?
A68. Early picks give highest gain per weight unit.
Q69. What common mistake occurs with ratio-based ordering?
A69. A common mistake is integer division that truncates ratio values.
Q70. Name one application of value-to-weight ratio.
A70. It is used in cargo-loading heuristics with divisible loads.
Q71. Why is 0/1 knapsack not purely greedy?
A71. Because taking the best immediate ratio can block a better whole-item combination.
Q72. What is the main idea behind greedy failure in 0/1 knapsack?
A72. Indivisibility creates combinational interactions among choices.
Q73. What input suits this greedy-failure explanation?
A73. It suits knapsack problems where items are indivisible.
Q74. What is one advantage of knowing greedy failure in 0/1 knapsack?
A74. It motivates using dynamic programming for exact solutions.
Q75. What is one limitation of this explanation?
A75. It does not provide the optimal value by itself.
Q76. Give one simple example where 0/1 greedy fails.
A76. A top-ratio item can prevent selecting two moderate items with higher combined value.
Q77. When is this greedy-failure concept preferred?
A77. It is preferred while choosing between greedy and DP approaches.
Q78. What output property is expected from this concept?
A78. It clarifies why local ratio choice may be suboptimal.
Q79. What common mistake occurs with 0/1 knapsack reasoning?
A79. A common mistake is applying fractional logic directly to 0/1 case.
Q80. Name one application of this concept.
A80. It is used in syllabus justification for knapsack DP.
Q81. What is a minimum spanning tree?
A81. A minimum spanning tree connects all vertices with minimum total edge weight and no cycles.
Q82. What is the main idea of a minimum spanning tree?
A82. Connect all nodes cheaply while maintaining tree structure.
Q83. What input suits minimum spanning tree algorithms?
A83. It suits connected weighted undirected graphs.
Q84. What is one advantage of minimum spanning tree modeling?
A84. It gives cost-efficient network design.
Q85. What is one limitation of minimum spanning tree modeling?
A85. It does not optimize shortest path between every pair.
Q86. Give one simple example of minimum spanning tree use.
A86. Designing low-cost cable layout among buildings.
Q87. When is minimum spanning tree preferred?
A87. It is preferred when full connectivity with low total cost is needed.
Q88. What output property is expected from minimum spanning tree algorithms?
A88. Result has exactly n-1 edges and minimum total weight.
Q89. What common mistake occurs in minimum spanning tree tasks?
A89. A common mistake is including an edge that creates a cycle.
Q90. Name one application of minimum spanning tree.
A90. It is used in backbone network planning.
Q91. What is the cut property idea?
A91. It states that the lightest edge crossing a valid cut is safe for an MST.
Q92. What is the main idea of the cut property idea?
A92. Certain minimum crossing edges can be added without losing optimality.
Q93. What input suits cut property reasoning?
A93. It suits proofs for Kruskal and Prim correctness.
Q94. What is one advantage of cut property idea?
A94. It provides a direct safety argument for edge choices.
Q95. What is one limitation of cut property idea?
A95. It needs careful definition of the cut and candidate edge set.
Q96. Give one simple example of cut property idea.
A96. Between chosen and unchosen vertex sets, the smallest crossing edge is safe.
Q97. When is cut property idea preferred?
A97. It is preferred in MST proof sketches.
Q98. What output property is expected from cut-property-safe choice?
A98. The partial edge set remains extendable to an MST.
Q99. What common mistake occurs with cut property idea?
A99. A common mistake is selecting a light edge that does not cross the intended cut.
Q100. Name one application of cut property idea.
A100. It is used to justify greedy edge additions in MST algorithms.
Q101. What is Kruskal algorithm?
A101. Kruskal algorithm builds an MST by adding the next lightest non-cycling edge.
Q102. What is the main idea of Kruskal algorithm?
A102. Sort edges by weight and accept safe edges greedily.
Q103. What input suits Kruskal algorithm?
A103. It suits sparse weighted undirected graphs.
Q104. What is one advantage of Kruskal algorithm?
A104. It is simple and works well with disjoint-set support.
Q105. What is one limitation of Kruskal algorithm?
A105. Edge sorting cost is required upfront.
Q106. Give one simple example of Kruskal algorithm.
A106. Add edges in increasing weight while skipping edges that form cycles.
Q107. When is Kruskal algorithm preferred?
A107. It is preferred when edge list representation is convenient.
Q108. What output property is expected from Kruskal algorithm?
A108. It returns a minimum spanning tree if the graph is connected.
Q109. What common mistake occurs in Kruskal algorithm?
A109. A common mistake is not checking connectivity of components before union.
Q110. Name one application of Kruskal algorithm.
A110. It is used in low-cost link planning in sparse networks.
Q111. What is disjoint set union?
A111. Disjoint set union is a structure that tracks components with find and union operations.
Q112. What is the main idea of disjoint set union?
A112. It quickly checks whether two vertices belong to the same component.
Q113. What input suits disjoint set union?
A113. It suits dynamic component-merging tasks like Kruskal.
Q114. What is one advantage of disjoint set union?
A114. It provides near-constant practical operations with path compression and rank heuristics.
Q115. What is one limitation of disjoint set union?
A115. It does not store full path or tree structure details.
Q116. Give one simple example of disjoint set union.
A116. Union two vertex sets when an MST edge is accepted.
Q117. When is disjoint set union preferred?
A117. It is preferred in repeated cycle checks among components.
Q118. What output property is expected from disjoint set union operations?
A118. Find returns consistent representative for each current component.
Q119. What common mistake occurs in disjoint set union?
A119. A common mistake is forgetting to initialize each element as its own parent.
Q120. Name one application of disjoint set union.
A120. It is used in graph connectivity and Kruskal implementations.
Q121. What is cycle detection in Kruskal?
A121. It is the step of rejecting an edge if both endpoints already belong to the same component.
Q122. What is the main idea of cycle detection in Kruskal?
A122. Preventing cycles keeps the selected edge set a forest during growth.
Q123. What input suits cycle detection in Kruskal?
A123. It suits each candidate edge in sorted order.
Q124. What is one advantage of cycle detection in Kruskal?
A124. It guarantees tree feasibility while adding low-weight edges.
Q125. What is one limitation of cycle detection in Kruskal?
A125. Incorrect component tracking can invalidate results.
Q126. Give one simple example of cycle detection in Kruskal.
A126. If find(u) equals find(v), edge (u,v) is skipped.
Q127. When is cycle detection in Kruskal preferred?
A127. It is used before every union decision.
Q128. What output property is expected from cycle detection in Kruskal?
A128. Accepted edges remain acyclic at every step.
Q129. What common mistake occurs in cycle detection in Kruskal?
A129. A common mistake is unioning endpoints before comparing representatives.
Q130. Name one application of cycle detection in Kruskal.
A130. It is used in MST solvers for infrastructure planning.
Q131. What is Prim algorithm?
A131. Prim algorithm grows an MST from a start vertex by adding the minimum edge to a new vertex.
Q132. What is the main idea of Prim algorithm?
A132. Expand one connected tree by always choosing cheapest frontier edge.
Q133. What input suits Prim algorithm?
A133. It suits weighted undirected graphs, especially with adjacency structures.
Q134. What is one advantage of Prim algorithm?
A134. It is efficient with priority queue on dense-to-moderate graphs.
Q135. What is one limitation of Prim algorithm?
A135. It requires careful key updates for correctness and speed.
Q136. Give one simple example of Prim algorithm.
A136. Start at one node and repeatedly attach cheapest edge to an unvisited node.
Q137. When is Prim algorithm preferred?
A137. It is preferred with adjacency-list and heap implementations.
Q138. What output property is expected from Prim algorithm?
A138. It returns an MST for connected weighted undirected graph.
Q139. What common mistake occurs in Prim algorithm?
A139. A common mistake is not updating a vertex key when a cheaper connecting edge appears.
Q140. Name one application of Prim algorithm.
A140. It is used for local area network design.
Q141. What is the priority queue role in Prim?
A141. It stores frontier vertices by current minimum connection cost.
Q142. What is the main idea of priority queue use in Prim?
A142. Always extract the vertex with smallest key efficiently.
Q143. What input suits priority queue optimization in Prim?
A143. It suits large graphs where repeated minimum selection is expensive otherwise.
Q144. What is one advantage of priority queue in Prim?
A144. It significantly reduces time for repeated minimum-key operations.
Q145. What is one limitation of priority queue in Prim?
A145. Decrease-key handling can be implementation-dependent.
Q146. Give one simple example of priority queue in Prim.
A146. Vertices with tentative keys are kept in min-heap order.
Q147. When is priority queue in Prim preferred?
A147. It is preferred for scalable MST implementations.
Q148. What output property is expected from priority-queue Prim?
A148. The next chosen vertex always has minimum known connection key.
Q149. What common mistake occurs with priority queue in Prim?
A149. A common mistake is processing stale heap entries without visited checks.
Q150. Name one application of priority queue in Prim.
A150. It is used in high-performance graph libraries.
Q151. What is shortest path concept in Unit 3 context?
A151. It is the idea of finding minimum total edge-weight path from source to destination.
Q152. What is the main idea of shortest path concept?
A152. Relax path estimates until best known distances become final.
Q153. What input suits shortest path concept discussion?
A153. It suits weighted graphs and route-selection tasks.
Q154. What is one advantage of shortest path concept?
A154. It gives optimal travel or transfer cost decisions.
Q155. What is one limitation of shortest path concept?
A155. Different edge constraints require different algorithms.
Q156. Give one simple example of shortest path concept.
A156. Choosing minimum-time path between two stations in a network.
Q157. When is shortest path concept preferred?
A157. It is preferred in routing and navigation reasoning.
Q158. What output property is expected from shortest path solutions?
A158. Distances satisfy optimality with no cheaper alternative path.
Q159. What common mistake occurs in shortest path reasoning?
A159. A common mistake is ignoring edge-weight assumptions of chosen method.
Q160. Name one application of shortest path concept.
A160. It is used in map-routing and packet-routing systems.
Q161. What is relaxation concept?
A161. Relaxation tries to improve a known path estimate using one edge.
Q162. What is the main idea of relaxation concept?
A162. If going through one edge gives smaller distance, update estimate and parent.
Q163. What input suits relaxation concept?
A163. It suits iterative shortest-path algorithms.
Q164. What is one advantage of relaxation concept?
A164. It provides a local update rule that drives global optimal distances.
Q165. What is one limitation of relaxation concept?
A165. Wrong iteration strategy can leave estimates incomplete.
Q166. Give one simple example of relaxation concept.
A166. If dist[u] plus weight(u,v) is less than dist[v], then dist[v] is updated.
Q167. When is relaxation concept preferred?
A167. It is preferred in Dijkstra-like and Bellman-Ford-like updates.
Q168. What output property is expected from successful relaxation process?
A168. No edge can further reduce any final distance estimate.
Q169. What common mistake occurs in relaxation concept?
A169. A common mistake is updating distance but not predecessor pointer.
Q170. Name one application of relaxation concept.
A170. It is used in path reconstruction after shortest-path computation.
Q171. What is dynamic programming?
A171. Dynamic programming solves problems by storing subproblem answers and reusing them.
Q172. What is the main idea of dynamic programming?
A172. Break the problem into states and combine solved smaller states.
Q173. What input suits dynamic programming?
A173. It suits problems with optimal substructure and overlapping subproblems.
Q174. What is one advantage of dynamic programming?
A174. It avoids repeated recomputation and gives exact optimal solutions.
Q175. What is one limitation of dynamic programming?
A175. It can require significant memory for large state spaces.
Q176. Give one simple example of dynamic programming.
A176. Computing LCS length using a table of prefix pairs.
Q177. When is dynamic programming preferred?
A177. It is preferred when greedy strategy is not always correct.
Q178. What output property is expected from dynamic programming?
A178. It returns optimal value based on defined recurrence.
Q179. What common mistake occurs in dynamic programming?
A179. A common mistake is defining an incomplete or inconsistent state.
Q180. Name one application of dynamic programming.
A180. It is used in knapsack, LCS, and matrix-chain problems.
Q181. What is memoization?
A181. Memoization is top-down DP that caches results of recursive calls.
Q182. What is the main idea of memoization?
A182. Compute a state once and reuse cached value on later calls.
Q183. What input suits memoization?
A183. It suits recursive formulations with repeated subcalls.
Q184. What is one advantage of memoization?
A184. It keeps recursive clarity while reducing duplicate work.
Q185. What is one limitation of memoization?
A185. Recursive overhead and stack depth can still be significant.
Q186. Give one simple example of memoization.
A186. Store computed knapsack state value by index and capacity.
Q187. When is memoization preferred?
A187. It is preferred when only part of state space is actually visited.
Q188. What output property is expected from memoization?
A188. Returned values remain consistent for identical state inputs.
Q189. What common mistake occurs in memoization?
A189. A common mistake is missing cache key dimensions in state representation.
Q190. Name one application of memoization.
A190. It is used in recursive LCS and matrix-chain solvers.
Q191. What is tabulation?
A191. Tabulation is bottom-up DP that fills a table in dependency order.
Q192. What is the main idea of tabulation?
A192. Build answers iteratively from base states to target state.
Q193. What input suits tabulation?
A193. It suits problems with clear state ordering.
Q194. What is one advantage of tabulation?
A194. It avoids recursion overhead and stack usage.
Q195. What is one limitation of tabulation?
A195. It may fill states that are never needed.
Q196. Give one simple example of tabulation.
A196. Fill coin-change table from smaller amounts toward target amount.
Q197. When is tabulation preferred?
A197. It is preferred when dependencies are simple and full table size is manageable.
Q198. What output property is expected from tabulation?
A198. Final table entry gives required optimal value or count.
Q199. What common mistake occurs in tabulation?
A199. A common mistake is incorrect loop order that violates dependencies.
Q200. Name one application of tabulation.
A200. It is used in iterative 0/1 knapsack implementations.
Q201. What are overlapping subproblems?
A201. They are repeated subproblems that appear multiple times in naive recursion.
Q202. What is the main idea of overlapping subproblems?
A202. Repetition allows savings by caching or tabulating state values.
Q203. What input suits overlapping-subproblem analysis?
A203. It suits recursion trees with repeated state nodes.
Q204. What is one advantage of identifying overlapping subproblems?
A204. It indicates that dynamic programming can reduce time significantly.
Q205. What is one limitation of overlapping-subproblem concept?
A205. Overlap alone is not enough without valid optimal substructure.
Q206. Give one simple example of overlapping subproblems.
A206. LCS repeatedly solves the same prefix-pair subcases.
Q207. When are overlapping subproblems preferred in analysis?
A207. They are preferred as a trigger to move from recursion to DP.
Q208. What output property is expected after handling overlaps?
A208. Duplicate computations are removed while preserving correctness.
Q209. What common mistake occurs with overlap analysis?
A209. A common mistake is treating distinct states as identical due to weak state keys.
Q210. Name one application of overlapping-subproblem concept.
A210. It is used to justify DP in coin change and knapsack.
Q211. What is assembly line scheduling DP?
A211. It is DP for minimizing total processing time across two production lines with transfer costs.
Q212. What is the main idea of assembly line scheduling DP?
A212. Track best time to reach each station on each line.
Q213. What input suits assembly line scheduling DP?
A213. It suits staged manufacturing with line-switch options.
Q214. What is one advantage of assembly line scheduling DP?
A214. It gives exact minimum time with structured transitions.
Q215. What is one limitation of assembly line scheduling DP?
A215. Model assumptions may simplify real factory constraints.
Q216. Give one simple example of assembly line scheduling DP.
A216. Choose between staying on current line or switching at each station.
Q217. When is assembly line scheduling DP preferred?
A217. It is preferred in production planning with fixed station order.
Q218. What output property is expected from assembly line scheduling DP?
A218. It returns minimum completion time and chosen line path.
Q219. What common mistake occurs in assembly line scheduling DP?
A219. A common mistake is ignoring entry or exit time terms.
Q220. Name one application of assembly line scheduling DP.
A220. It is used in manufacturing workflow optimization.
Q221. What is coin change DP?
A221. Coin change DP computes minimum coins or number of ways for a target amount.
Q222. What is the main idea of coin change DP?
A222. Build target answers from smaller amounts using coin transitions.
Q223. What input suits coin change DP?
A223. It suits repeated denomination-combination evaluation problems.
Q224. What is one advantage of coin change DP?
A224. It provides exact optimal or counting results systematically.
Q225. What is one limitation of coin change DP?
A225. Large target amounts can increase table size and runtime.
Q226. Give one simple example of coin change DP.
A226. Compute minimum coins for amount 11 using coins 1, 5, and 6.
Q227. When is coin change DP preferred?
A227. It is preferred when greedy coin choice is not always optimal.
Q228. What output property is expected from coin change DP?
A228. Target table cell gives final optimal count or total ways.
Q229. What common mistake occurs in coin change DP?
A229. A common mistake is wrong initialization for unreachable amounts.
Q230. Name one application of coin change DP.
A230. It is used in payment and denomination planning tools.
Q231. What is 0/1 knapsack DP?
A231. 0/1 knapsack DP finds maximum value using indivisible items under capacity.
Q232. What is the main idea of 0/1 knapsack DP?
A232. For each item and capacity, choose include or exclude transition.
Q233. What input suits 0/1 knapsack DP?
A233. It suits indivisible item selection with weight limits.
Q234. What is one advantage of 0/1 knapsack DP?
A234. It guarantees optimal value unlike simple greedy heuristics.
Q235. What is one limitation of 0/1 knapsack DP?
A235. State table can be large for high capacity values.
Q236. Give one simple example of 0/1 knapsack DP.
A236. Compute best value from three items for capacity five.
Q237. When is 0/1 knapsack DP preferred?
A237. It is preferred when item splitting is not allowed.
Q238. What output property is expected from 0/1 knapsack DP?
A238. Final state gives maximum achievable value within capacity.
Q239. What common mistake occurs in 0/1 knapsack DP?
A239. A common mistake is using forward capacity loop in one-dimensional update incorrectly.
Q240. Name one application of 0/1 knapsack DP.
A240. It is used in budgeted project selection problems.
Q241. What is LCS DP?
A241. LCS DP computes length of longest common subsequence between two strings.
Q242. What is the main idea of LCS DP?
A242. Use prefix-pair states and recurrence based on character match or skip.
Q243. What input suits LCS DP?
A243. It suits sequence comparison and similarity analysis.
Q244. What is one advantage of LCS DP?
A244. It gives exact subsequence length and can reconstruct sequence.
Q245. What is one limitation of LCS DP?
A245. Table size grows with product of string lengths.
Q246. Give one simple example of LCS DP.
A246. LCS of ABCD and ACBD has length three.
Q247. When is LCS DP preferred?
A247. It is preferred in text and bio-sequence alignment basics.
Q248. What output property is expected from LCS DP?
A248. Final cell stores optimal LCS length for full strings.
Q249. What common mistake occurs in LCS DP?
A249. A common mistake is confusing subsequence with substring constraints.
Q250. Name one application of LCS DP.
A250. It is used in file-difference and version comparison tools.
Q251. What is matrix chain multiplication DP?
A251. It finds minimum scalar multiplication cost for multiplying a chain of matrices.
Q252. What is the main idea of matrix chain multiplication DP?
A252. Try all split points and keep minimum cost for each interval.
Q253. What input suits matrix chain multiplication DP?
A253. It suits matrix products where parenthesization order is flexible.
Q254. What is one advantage of matrix chain multiplication DP?
A254. It finds globally optimal parenthesization cost exactly.
Q255. What is one limitation of matrix chain multiplication DP?
A255. Implementation is more complex than direct fixed-order multiplication.
Q256. Give one simple example of matrix chain multiplication DP.
A256. Different parenthesizations of three matrices can have very different costs.
Q257. When is matrix chain multiplication DP preferred?
A257. It is preferred in query planners and linear algebra optimization.
Q258. What output property is expected from matrix chain multiplication DP?
A258. It returns minimum multiplication cost and best split structure.
Q259. What common mistake occurs in matrix chain multiplication DP?
A259. A common mistake is using wrong index boundaries for interval lengths.
Q260. Name one application of matrix chain multiplication DP.
A260. It is used in compiler and database optimization.
Q261. What is state transition design in DP?
A261. It is the process of defining how one state value is derived from prior states.
Q262. What is the main idea of state transition design in DP?
A262. Express optimal value relation clearly for every state.
Q263. What input suits state transition design in DP?
A263. It suits optimization/counting problems with recursive dependencies.
Q264. What is one advantage of state transition design in DP?
A264. A good transition ensures correctness and efficient filling order.
Q265. What is one limitation of state transition design in DP?
A265. Poor transition design leads to wrong answers or high complexity.
Q266. Give one simple example of state transition design in DP.
A266. In knapsack, state depends on excluding or including current item.
Q267. When is state transition design in DP preferred?
A267. It is preferred at the start of any DP formulation.
Q268. What output property is expected from correct state transition design?
A268. Every state value is computable from already valid smaller states.
Q269. What common mistake occurs in state transition design?
A269. A common mistake is missing one valid predecessor transition.
Q270. Name one application of state transition design.
A270. It is used in all syllabus DP models.
Q271. What is base case design in DP?
A271. Base case design sets initial known values that start recurrence computation.
Q272. What is the main idea of base case design in DP?
A272. It anchors transitions so all later states are well-defined.
Q273. What input suits base case design in DP?
A273. It suits every DP table or memoization structure.
Q274. What is one advantage of base case design in DP?
A274. Correct bases prevent undefined states and logic gaps.
Q275. What is one limitation of base case design in DP?
A275. Incorrect bases propagate errors throughout the table.
Q276. Give one simple example of base case design in DP.
A276. LCS base row and base column are set to zero.
Q277. When is base case design in DP preferred?
A277. It is preferred before writing recurrence loops.
Q278. What output property is expected from proper base case design?
A278. Recurrence evaluation proceeds without invalid references.
Q279. What common mistake occurs in base case design in DP?
A279. A common mistake is forgetting impossible-state initialization.
Q280. Name one application of base case design in DP.
A280. It is essential in coin change and knapsack initialization.
Q281. What is traceback or reconstruction in DP?
A281. It is the process of recovering chosen decisions from computed DP states.
Q282. What is the main idea of traceback or reconstruction in DP?
A282. Follow stored parent choices or compare neighboring states backward.
Q283. What input suits traceback in DP?
A283. It suits DP tasks needing actual solution structure, not only value.
Q284. What is one advantage of traceback in DP?
A284. It provides interpretable chosen items, sequence, or path.
Q285. What is one limitation of traceback in DP?
A285. It may require extra memory for parent pointers.
Q286. Give one simple example of traceback in DP.
A286. Reconstruct selected items from final knapsack cell by backtracking decisions.
Q287. When is traceback in DP preferred?
A287. It is preferred when output must include actual decision set.
Q288. What output property is expected from traceback in DP?
A288. Reconstructed solution should match optimal value in DP table.
Q289. What common mistake occurs in traceback in DP?
A289. A common mistake is moving to wrong predecessor when equal values appear.
Q290. Name one application of traceback in DP.
A290. It is used to print LCS string and matrix-chain parenthesization.
Q291. What is greedy versus DP comparison?
A291. It compares local-choice immediate methods with state-based exhaustive optimization over subproblems.
Q292. What is the main idea of greedy versus DP comparison?
A292. Greedy is faster and simpler when safe, while DP is broader and exact under recurrence.
Q293. What input suits greedy versus DP comparison?
A293. It suits optimization problems where method choice is unclear.
Q294. What is one advantage of greedy versus DP comparison?
A294. It helps select the right paradigm before implementation.
Q295. What is one limitation of greedy versus DP comparison?
A295. It requires proof-level understanding, not only runtime intuition.
Q296. Give one simple example of greedy versus DP comparison.
A296. Fractional knapsack is greedy-optimal, but 0/1 knapsack needs DP.
Q297. When is greedy versus DP comparison preferred?
A297. It is preferred during algorithm design and exam method selection.
Q298. What output property is expected from correct greedy versus DP comparison?
A298. Chosen method should align with correctness requirements.
Q299. What common mistake occurs in greedy versus DP comparison?
A299. A common mistake is choosing greedy only because it is faster without proof.
Q300. Name one application of greedy versus DP comparison.
A300. It is used to pick suitable strategy in scheduling, knapsack, and sequence problems.
