# Very Short Answer Questions

Q1. What is an algorithm?
A1. An algorithm is a finite, unambiguous sequence of steps to solve a problem.

Q2. State one key property of an algorithm.
A2. Every valid algorithm must terminate after a finite number of steps.

Q3. What does an algorithm describe in computation?
A3. It describes the exact procedure that transforms input into output.

Q4. Why is an algorithm used before coding?
A4. It provides a language-independent plan for implementation and analysis.

Q5. Give one simple example of an algorithmic task.
A5. Finding the maximum element in an array is an algorithmic task.

Q6. How does an algorithm help compare solutions?
A6. It lets us compare correctness and complexity before implementation details.

Q7. What is a common misunderstanding about algorithms?
A7. A common misunderstanding is that an algorithm must be written in a programming language.

Q8. How is an algorithm connected to case analysis?
A8. Different inputs lead to best, average, and worst running behavior.

Q9. How is an algorithm linked to asymptotic analysis?
A9. Its growth with input size is summarized using asymptotic notation.

Q10. Mention one exam point about algorithms.
A10. An algorithm must satisfy input, output, definiteness, finiteness, and effectiveness.

Q11. What is finiteness in an algorithm?
A11. Finiteness means the algorithm must stop after a limited number of steps.

Q12. State one key property of finiteness.
A12. Finiteness guarantees termination for every valid input.

Q13. What does finiteness ensure during execution?
A13. It ensures the process does not run forever.

Q14. Why is finiteness important in analysis?
A14. Without finiteness, time complexity is not meaningfully bounded.

Q15. Give one simple example showing finiteness.
A15. A loop with a counter from 1 to n is finite because it has n iterations.

Q16. How does finiteness help compare algorithms?
A16. It separates executable methods from non-terminating procedures.

Q17. What is a common misunderstanding about finiteness?
A17. Some students confuse long-running algorithms with non-terminating ones.

Q18. How is finiteness connected to best and worst case?
A18. Both best and worst case assume the algorithm eventually terminates.

Q19. How is finiteness linked to asymptotic notation?
A19. Asymptotic bounds apply only to terminating computations.

Q20. Mention one exam point about finiteness.
A20. Finiteness is a mandatory characteristic in standard algorithm definitions.

Q21. What is definiteness in an algorithm?
A21. Definiteness means every step is precisely and unambiguously specified.

Q22. State one key property of definiteness.
A22. Each instruction must have only one clear interpretation.

Q23. What does definiteness prevent?
A23. It prevents ambiguity that can cause inconsistent outputs.

Q24. Why is definiteness needed before implementation?
A24. Programmers can implement only instructions that are explicitly defined.

Q25. Give one simple example of definiteness.
A25. “Set i = i + 1” is definite, while “increase i suitably” is not.

Q26. How does definiteness help compare algorithms?
A26. It ensures both algorithms are evaluated under precise operational steps.

Q27. What is a common misunderstanding about definiteness?
A27. Natural-language vagueness is often mistaken for acceptable algorithm steps.

Q28. How is definiteness connected to case analysis?
A28. Case behavior is measurable only when each operation is exact.

Q29. How is definiteness linked to asymptotic analysis?
A29. Operation counting requires definite instructions.

Q30. Mention one exam point about definiteness.
A30. Definiteness is checked by asking whether another person can execute the steps exactly.

Q31. What is input specification in an algorithm?
A31. Input specification states the type, format, and limits of accepted data.

Q32. State one key property of input specification.
A32. It must clearly define valid domain constraints.

Q33. What does input specification control?
A33. It controls what instances the algorithm is designed to solve.

Q34. Why is input specification important in analysis?
A34. Complexity depends directly on how input size is defined.

Q35. Give one simple example of input specification.
A35. “Input: an array A of n integers” is a valid specification.

Q36. How does input specification help compare algorithms?
A36. Fair comparison requires the same input model for all algorithms.

Q37. What is a common misunderstanding about input specification?
A37. Ignoring input constraints often leads to invalid complexity claims.

Q38. How is input specification connected to best and worst case?
A38. Cases are defined over the set of legal inputs.

Q39. How is input specification linked to asymptotic notation?
A39. Asymptotic growth is expressed as a function of input size n.

Q40. Mention one exam point about input specification.
A40. Always define n before writing time complexity.

Q41. What is output specification in an algorithm?
A41. Output specification defines the required result format and correctness condition.

Q42. State one key property of output specification.
A42. It must state exactly what the algorithm must produce.

Q43. What does output specification enable?
A43. It enables verification of algorithm correctness.

Q44. Why is output specification needed in design?
A44. Clear outputs guide both logic and testing criteria.

Q45. Give one simple example of output specification.
A45. “Output: index of key if found, otherwise -1” is explicit output specification.

Q46. How does output specification help compare algorithms?
A46. Algorithms are comparable only when they solve the same output requirement.

Q47. What is a common misunderstanding about output specification?
A47. Many confuse intermediate values with final required outputs.

Q48. How is output specification connected to case analysis?
A48. Case analysis compares effort to produce the required output under different inputs.

Q49. How is output specification linked to asymptotic notation?
A49. Complexity summarizes resources needed to reach the specified output.

Q50. Mention one exam point about output specification.
A50. Correctness means every valid input maps to the specified output behavior.

Q51. What is effectiveness in an algorithm?
A51. Effectiveness means each step is basic enough to execute in finite time.

Q52. State one key property of effectiveness.
A52. Every instruction must be practically executable, not merely theoretical.

Q53. What does effectiveness ensure in practice?
A53. It ensures the algorithm can actually be carried out by a machine.

Q54. Why is effectiveness important in performance study?
A54. Non-effective steps make cost measurement meaningless.

Q55. Give one simple example of effectiveness.
A55. Arithmetic addition is effective, while “guess the answer” is not.

Q56. How does effectiveness help compare algorithms?
A56. It ensures both methods use realizable operations.

Q57. What is a common misunderstanding about effectiveness?
A57. Abstract ideas are often mistaken for executable steps.

Q58. How is effectiveness connected to best and worst case?
A58. Case analysis assumes each step has an executable cost.

Q59. How is effectiveness linked to asymptotic analysis?
A59. Asymptotic models count effective primitive operations.

Q60. Mention one exam point about effectiveness.
A60. Effectiveness is checked at the level of individual algorithm steps.

Q61. What is correctness of an algorithm?
A61. Correctness means the algorithm produces the right output for all valid inputs.

Q62. State one key property of correctness.
A62. Correctness combines partial correctness with termination.

Q63. What does correctness guarantee?
A63. It guarantees reliability of produced results.

Q64. Why is correctness verified before optimization?
A64. An incorrect fast algorithm is still useless.

Q65. Give one simple method to reason about correctness.
A65. Use loop invariants or induction on input size.

Q66. How does correctness help compare algorithms?
A66. Only correct algorithms can be meaningfully compared by complexity.

Q67. What is a common misunderstanding about correctness?
A67. Passing a few test cases is often mistaken for full correctness.

Q68. How is correctness connected to case analysis?
A68. Correctness must hold in best, average, and worst input cases.

Q69. How is correctness linked to asymptotic notation?
A69. Asymptotic bounds matter only for algorithms that are correct.

Q70. Mention one exam point about correctness.
A70. State assumptions clearly when presenting a correctness argument.

Q71. What is algorithmic efficiency?
A71. Efficiency describes how economically an algorithm uses time and space.

Q72. State one key property of efficiency.
A72. Efficiency depends on growth trend, not only small-input runtime.

Q73. What does efficiency measure beyond speed?
A73. It also measures memory usage and scalability.

Q74. Why is efficiency analyzed asymptotically?
A74. Asymptotic analysis removes machine-dependent constants.

Q75. Give one simple efficiency comparison.
A75. O(n log n) sorting scales better than O(n^2) sorting for large n.

Q76. How does efficiency help compare design choices?
A76. It reveals which approach scales better with input growth.

Q77. What is a common misunderstanding about efficiency?
A77. Lower runtime for tiny n does not always imply better asymptotic efficiency.

Q78. How is efficiency connected to case analysis?
A78. Efficiency is reported separately for best, average, and worst cases.

Q79. How is efficiency linked to asymptotic notation?
A79. Big-O, Big-Omega, and Big-Theta summarize efficiency growth rates.

Q80. Mention one exam point about efficiency.
A80. Always specify both time and space perspective when asked about efficiency.

Q81. What is pseudocode?
A81. Pseudocode is a structured, language-independent way to describe algorithms.

Q82. State one key property of pseudocode.
A82. It emphasizes logic flow rather than syntax details.

Q83. What does pseudocode improve in algorithm study?
A83. It improves readability and correctness discussion.

Q84. Why is pseudocode used in design paradigms?
A84. It expresses strategy clearly before implementation decisions.

Q85. Give one simple pseudocode component.
A85. Conditional branches like IF-ELSE are standard pseudocode components.

Q86. How does pseudocode help compare algorithms?
A86. It exposes control structure and operation counts in a common form.

Q87. What is a common misunderstanding about pseudocode?
A87. Many treat pseudocode as code that must follow one strict syntax.

Q88. How is pseudocode connected to case analysis?
A88. Cases are derived by inspecting loops and branches in pseudocode.

Q89. How is pseudocode linked to asymptotic analysis?
A89. Complexity is estimated by counting pseudocode operations.

Q90. Mention one exam point about pseudocode.
A90. Keep pseudocode deterministic and precise for better analysis marks.

Q91. What is a primitive operation?
A91. A primitive operation is a basic constant-time step in the cost model.

Q92. State one key property of primitive operations.
A92. Their count approximates running time growth.

Q93. What does primitive operation counting provide?
A93. It provides a machine-independent estimate of algorithm time.

Q94. Why is primitive counting used in asymptotic analysis?
A94. It simplifies performance comparison by abstracting hardware details.

Q95. Give one simple primitive operation example.
A95. Integer comparison inside a loop is a primitive operation.

Q96. How does primitive counting help compare algorithms?
A96. The algorithm with slower growth in operation count scales better.

Q97. What is a common misunderstanding about primitive counting?
A97. Students often include unrelated I/O overhead in abstract step counts.

Q98. How is primitive counting connected to best and worst case?
A98. Different input patterns cause different numbers of primitive operations.

Q99. How is primitive counting linked to asymptotic notation?
A99. The counted function is simplified to an asymptotic class.

Q100. Mention one exam point about primitive operations.
A100. Define the chosen primitive before deriving complexity.

Q101. What is time complexity?
A101. Time complexity is the growth of running steps as input size increases.

Q102. State one key property of time complexity.
A102. It is usually expressed as a function T(n).

Q103. What does time complexity ignore intentionally?
A103. It ignores machine constants and low-order terms in asymptotic form.

Q104. Why is time complexity central in Unit 1?
A104. It provides the primary basis for algorithm performance comparison.

Q105. Give one simple example of time complexity.
A105. A single loop over n elements typically has O(n) time complexity.

Q106. How does time complexity help compare algorithms?
A106. It predicts scalability for large inputs.

Q107. What is a common misunderstanding about time complexity?
A107. O(n) is sometimes wrongly assumed always faster than O(n log n) for small n.

Q108. How is time complexity connected to case analysis?
A108. Time can differ across best, average, and worst inputs.

Q109. How is time complexity linked to asymptotic notation?
A109. Asymptotic notation summarizes its growth class.

Q110. Mention one exam point about time complexity.
A110. Write the dominant term after simplification.

Q111. What is space complexity?
A111. Space complexity is the total memory required as a function of input size.

Q112. State one key property of space complexity.
A112. It includes input space and auxiliary space requirements.

Q113. What does auxiliary space mean?
A113. Auxiliary space is extra memory used besides the input storage.

Q114. Why is space complexity important in design?
A114. Memory limits can make a faster algorithm impractical.

Q115. Give one simple example of space complexity.
A115. Merge sort needs O(n) auxiliary array space.

Q116. How does space complexity help compare algorithms?
A116. It reveals memory-performance tradeoffs between methods.

Q117. What is a common misunderstanding about space complexity?
A117. Input storage is often confused with additional working memory.

Q118. How is space complexity connected to case analysis?
A118. Space is often case-independent but recursion depth can vary by case.

Q119. How is space complexity linked to asymptotic notation?
A119. It is simplified to classes like O(1), O(log n), or O(n).

Q120. Mention one exam point about space complexity.
A120. Clearly distinguish total space from auxiliary space.

Q121. What is best-case complexity?
A121. Best-case complexity is the minimum time over all inputs of size n.

Q122. State one key property of best case.
A122. It gives an optimistic lower performance scenario.

Q123. What does best case depend on?
A123. It depends on the most favorable input arrangement.

Q124. Why is best case not sufficient alone?
A124. It can hide poor behavior on typical or difficult inputs.

Q125. Give one simple best-case example.
A125. Linear search has best case O(1) when key appears first.

Q126. How does best case help compare algorithms?
A126. It indicates potential speed under ideal conditions.

Q127. What is a common misunderstanding about best case?
A127. Best case is often wrongly treated as expected performance.

Q128. How is best case connected to average and worst case?
A128. It forms one endpoint of the full performance spectrum.

Q129. How is best case linked to asymptotic notation?
A129. It is often represented using lower-bound style expressions for that case.

Q130. Mention one exam point about best case.
A130. Always specify the input condition that produces the best case.

Q131. What is average-case complexity?
A131. Average-case complexity is expected time over a defined input distribution.

Q132. State one key property of average case.
A132. It requires an explicit probabilistic model of inputs.

Q133. What does average case represent practically?
A133. It approximates typical performance in real usage.

Q134. Why is average-case analysis difficult?
A134. Choosing a realistic input distribution is often hard.

Q135. Give one simple average-case example.
A135. Linear search average cost is O(n) under uniform random position.

Q136. How does average case help compare algorithms?
A136. It supports decisions for common operational workloads.

Q137. What is a common misunderstanding about average case?
A137. Many assume average case without stating any distribution assumption.

Q138. How is average case connected to best and worst case?
A138. It usually lies between the two extremes for the same n.

Q139. How is average case linked to asymptotic notation?
A139. Its expected-cost function is simplified asymptotically.

Q140. Mention one exam point about average case.
A140. Mention the assumed distribution whenever giving average complexity.

Q141. What is worst-case complexity?
A141. Worst-case complexity is the maximum time over all inputs of size n.

Q142. State one key property of worst case.
A142. It provides a guaranteed upper performance bound.

Q143. What does worst case ensure in systems?
A143. It ensures deadlines and resources can be provisioned safely.

Q144. Why is worst case widely reported?
A144. It is distribution-free and robust for guarantees.

Q145. Give one simple worst-case example.
A145. Linear search worst case is O(n) when key is absent.

Q146. How does worst case help compare algorithms?
A146. It compares reliability under the hardest input scenarios.

Q147. What is a common misunderstanding about worst case?
A147. Worst case is often mistaken as what happens on every run.

Q148. How is worst case connected to best and average case?
A148. It is the upper extreme among case-based complexity measures.

Q149. How is worst case linked to asymptotic notation?
A149. Big-O is commonly used to express worst-case upper growth.

Q150. Mention one exam point about worst case.
A150. State whether the bound is tight or only an upper estimate.

Q151. What is asymptotic analysis?
A151. Asymptotic analysis studies growth of resource usage as n becomes large.

Q152. State one key property of asymptotic analysis.
A152. It emphasizes growth order rather than exact runtime constants.

Q153. What does asymptotic analysis simplify?
A153. It simplifies complexity functions by dropping lower-order effects.

Q154. Why is asymptotic analysis machine-independent?
A154. Constant factors from hardware are abstracted away.

Q155. Give one simple asymptotic simplification example.
A155. 3n^2 + 5n + 7 simplifies to Theta(n^2).

Q156. How does asymptotic analysis help compare algorithms?
A156. It compares scalability using common growth classes.

Q157. What is a common misunderstanding about asymptotic analysis?
A157. Some think it predicts exact runtime for specific input sizes.

Q158. How is asymptotic analysis connected to case analysis?
A158. Best, average, and worst functions are each expressed asymptotically.

Q159. How is asymptotic analysis linked to notation systems?
A159. It is formalized using Big-O, Big-Omega, and Big-Theta.

Q160. Mention one exam point about asymptotic analysis.
A160. State the dominant term and justify why others are ignored.

Q161. What is Big-O notation?
A161. Big-O gives an asymptotic upper bound on growth.

Q162. State one key property of Big-O.
A162. It bounds a function by a constant multiple beyond some n0.

Q163. What does Big-O indicate about performance?
A163. It indicates maximum asymptotic growth rate under the chosen case.

Q164. Why is Big-O frequently used?
A164. It provides a convenient worst-case style guarantee.

Q165. Give one simple Big-O example.
A165. n^2 + 4n is O(n^2).

Q166. How does Big-O help compare algorithms?
A166. Smaller Big-O class generally indicates better scalability.

Q167. What is a common misunderstanding about Big-O?
A167. Big-O is wrongly treated as an exact equality.

Q168. How is Big-O connected to best and worst case?
A168. It can describe any case but is commonly used for worst case.

Q169. How is Big-O linked to asymptotic analysis?
A169. It is one of the primary asymptotic bounding tools.

Q170. Mention one exam point about Big-O.
A170. Include constants c and threshold n0 in formal proof statements.

Q171. What is Big-Omega notation?
A171. Big-Omega gives an asymptotic lower bound on growth.

Q172. State one key property of Big-Omega.
A172. It guarantees the function is at least a constant multiple eventually.

Q173. What does Big-Omega indicate in analysis?
A173. It indicates minimum asymptotic growth under the selected case.

Q174. Why is Big-Omega useful?
A174. It provides lower performance limits and impossibility insight.

Q175. Give one simple Big-Omega example.
A175. n^2 + n is Omega(n^2).

Q176. How does Big-Omega help compare algorithms?
A176. It compares guaranteed minimum work growth.

Q177. What is a common misunderstanding about Big-Omega?
A177. It is often confused with Big-O upper bounds.

Q178. How is Big-Omega connected to case analysis?
A178. It can express lower bounds for best, average, or worst functions.

Q179. How is Big-Omega linked to asymptotic notation?
A179. It complements Big-O by giving the opposite bound direction.

Q180. Mention one exam point about Big-Omega.
A180. Use c and n0 with inequality f(n) >= c g(n) in formal definitions.

Q181. What is Big-Theta notation?
A181. Big-Theta gives a tight asymptotic bound from both above and below.

Q182. State one key property of Big-Theta.
A182. It requires simultaneous Big-O and Big-Omega conditions.

Q183. What does Big-Theta indicate about growth?
A183. It indicates the exact order class up to constant factors.

Q184. Why is Big-Theta preferred when possible?
A184. It communicates tight complexity more precisely than a loose upper bound.

Q185. Give one simple Big-Theta example.
A185. 2n^2 + 3n is Theta(n^2).

Q186. How does Big-Theta help compare algorithms?
A186. It allows direct comparison of true asymptotic order.

Q187. What is a common misunderstanding about Big-Theta?
A187. Students sometimes claim Theta without proving both sides.

Q188. How is Big-Theta connected to case analysis?
A188. Each case can have its own tight bound.

Q189. How is Big-Theta linked to asymptotic analysis?
A189. It is the standard notation for dominant growth class.

Q190. Mention one exam point about Big-Theta.
A190. Justify upper and lower inequalities before concluding tightness.

Q191. What is order of growth in algorithm analysis?
A191. Order of growth describes how resource usage scales with n.

Q192. State one key property of order of growth.
A192. It is unaffected by constant multipliers in asymptotic form.

Q193. What does order of growth help predict?
A193. It predicts scalability on large input sizes.

Q194. Why is order of growth more useful than raw timing?
A194. It generalizes across machines and implementations.

Q195. Give one simple order-of-growth comparison.
A195. Linear growth scales better than quadratic growth for large n.

Q196. How does order of growth help compare paradigms?
A196. It reveals long-run efficiency differences between design approaches.

Q197. What is a common misunderstanding about order of growth?
A197. Small-n runtime is often mistaken for asymptotic superiority.

Q198. How is order of growth connected to best and worst case?
A198. Each case may have a different growth order.

Q199. How is order of growth linked to asymptotic notation?
A199. Asymptotic notation is the language used to report growth order.

Q200. Mention one exam point about order of growth.
A200. Mention dominant term and corresponding notation together.

Q201. What is constant-time complexity?
A201. Constant-time complexity means runtime does not grow with input size.

Q202. State one key property of O(1) behavior.
A202. It executes a fixed number of primitive steps.

Q203. What does O(1) indicate for scalability?
A203. It indicates excellent scalability with respect to n.

Q204. Why is O(1) often idealized?
A204. Real systems still have hidden constants and memory effects.

Q205. Give one simple O(1) example.
A205. Accessing A[i] in an array is typically O(1).

Q206. How does O(1) help compare algorithms?
A206. It provides a baseline for minimal growth rate.

Q207. What is a common misunderstanding about O(1)?
A207. O(1) does not mean the operation takes one CPU cycle.

Q208. How is O(1) connected to case analysis?
A208. Some algorithms have O(1) best case but higher worst case.

Q209. How is O(1) linked to asymptotic notation?
A209. It is the constant growth class in asymptotic hierarchy.

Q210. Mention one exam point about O(1).
A210. Clearly separate constant-time statements from average-time claims.

Q211. What is logarithmic-time complexity?
A211. Logarithmic complexity grows proportional to log n.

Q212. State one key property of O(log n) behavior.
A212. Input size is reduced by a constant factor each step.

Q213. What does O(log n) indicate for scaling?
A213. Runtime increases slowly even for large n.

Q214. Why is O(log n) common in divide-and-conquer steps?
A214. Repeated halving naturally leads to logarithmic depth.

Q215. Give one simple O(log n) example.
A215. Binary search runs in O(log n) time on sorted arrays.

Q216. How does O(log n) help compare algorithms?
A216. It is asymptotically better than linear scanning.

Q217. What is a common misunderstanding about O(log n)?
A217. The logarithm base changes constants but not asymptotic class.

Q218. How is O(log n) connected to case analysis?
A218. Balanced recursion often gives logarithmic best and worst depth.

Q219. How is O(log n) linked to asymptotic notation?
A219. It is a standard class between O(1) and O(n).

Q220. Mention one exam point about O(log n).
A220. State the reduction factor that creates logarithmic behavior.

Q221. What is linear-time complexity?
A221. Linear-time complexity grows directly proportional to input size n.

Q222. State one key property of O(n) behavior.
A222. Each input element is processed a constant number of times.

Q223. What does O(n) indicate about scalability?
A223. Runtime doubles approximately when input size doubles.

Q224. Why is O(n) considered practical?
A224. It scales reasonably for large inputs in many applications.

Q225. Give one simple O(n) example.
A225. Finding the maximum in an unsorted array takes O(n).

Q226. How does O(n) help compare algorithms?
A226. It outperforms superlinear classes for sufficiently large n.

Q227. What is a common misunderstanding about O(n)?
A227. O(n) does not imply exactly n operations.

Q228. How is O(n) connected to case analysis?
A228. Some algorithms are O(n) in worst case but O(1) in best case.

Q229. How is O(n) linked to asymptotic notation?
A229. It denotes first-order growth in asymptotic hierarchy.

Q230. Mention one exam point about O(n).
A230. Justify linearity by showing one dominant pass over data.

Q231. What is quadratic-time complexity?
A231. Quadratic complexity grows proportional to n^2.

Q232. State one key property of O(n^2) behavior.
A232. It often arises from two nested linear loops.

Q233. What does O(n^2) indicate for large inputs?
A233. Runtime increases rapidly as n grows.

Q234. Why is O(n^2) often avoided for big data?
A234. Its growth can make execution impractically slow.

Q235. Give one simple O(n^2) example.
A235. Basic bubble sort worst-case time is O(n^2).

Q236. How does O(n^2) help compare algorithms?
A236. It highlights when improved paradigms like divide-and-conquer are beneficial.

Q237. What is a common misunderstanding about O(n^2)?
A237. Small constants do not change its quadratic growth class.

Q238. How is O(n^2) connected to case analysis?
A238. Some quadratic algorithms have linear best cases but quadratic worst cases.

Q239. How is O(n^2) linked to asymptotic notation?
A239. It is represented as a polynomial growth class.

Q240. Mention one exam point about O(n^2).
A240. Identify nested-loop dependency to justify quadratic complexity.

Q241. What is a recurrence relation in algorithm analysis?
A241. A recurrence expresses running time in terms of smaller input sizes.

Q242. State one key property of recurrence relations.
A242. They model recursive algorithms directly.

Q243. What does a recurrence capture?
A243. It captures subproblem cost plus combine overhead.

Q244. Why are recurrences used in Unit 1?
A244. They enable formal derivation of recursive time complexity.

Q245. Give one simple recurrence example.
A245. Binary search follows T(n) = T(n/2) + O(1).

Q246. How do recurrences help compare algorithms?
A246. Solved recurrences reveal asymptotic growth differences.

Q247. What is a common misunderstanding about recurrences?
A247. Base conditions are often omitted, causing incomplete solutions.

Q248. How are recurrences connected to case analysis?
A248. Different recursive branches may produce different case recurrences.

Q249. How are recurrences linked to asymptotic notation?
A249. Their solutions are reported using Big-O, Omega, or Theta.

Q250. Mention one exam point about recurrences.
A250. Always state base case before solving a recurrence.

Q251. What is recursion depth?
A251. Recursion depth is the maximum number of active recursive calls.

Q252. State one key property of recursion depth.
A252. It strongly influences stack-space complexity.

Q253. What does recursion depth indicate for memory?
A253. Greater depth implies larger call-stack usage.

Q254. Why is recursion depth important in performance measurement?
A254. It affects both space usage and sometimes runtime overhead.

Q255. Give one simple recursion-depth example.
A255. Binary search recursion depth is O(log n).

Q256. How does recursion depth help compare methods?
A256. It distinguishes memory cost between recursive and iterative designs.

Q257. What is a common misunderstanding about recursion depth?
A257. Depth is often confused with total number of calls.

Q258. How is recursion depth connected to case analysis?
A258. Unbalanced recursion can worsen worst-case depth.

Q259. How is recursion depth linked to asymptotic notation?
A259. Depth growth is expressed as O(1), O(log n), or O(n).

Q260. Mention one exam point about recursion depth.
A260. Use depth to derive auxiliary stack-space complexity.

Q261. What is the substitution method?
A261. Substitution solves recurrences by guessing a bound and proving it inductively.

Q262. State one key property of substitution method.
A262. It requires validating both base case and inductive step.

Q263. What does substitution method establish?
A263. It establishes asymptotic upper, lower, or tight bounds.

Q264. Why is substitution method useful in Unit 1?
A264. It provides rigorous recurrence solutions beyond intuition.

Q265. Give one simple substitution-method use.
A265. It proves T(n) = 2T(n/2) + n is O(n log n).

Q266. How does substitution help compare recursive algorithms?
A266. Proven bounds allow direct growth comparison.

Q267. What is a common misunderstanding about substitution method?
A267. Guessing without induction proof is not a valid substitution solution.

Q268. How is substitution connected to case analysis?
A268. Different case recurrences can be solved separately by substitution.

Q269. How is substitution linked to asymptotic notation?
A269. The proved bound is expressed in asymptotic form.

Q270. Mention one exam point about substitution method.
A270. Expand enough algebra to show inequality constants clearly.

Q271. What is the recursion tree method?
A271. Recursion tree method visualizes recurrence costs level by level.

Q272. State one key property of recursion tree analysis.
A272. Total cost is obtained by summing all tree levels.

Q273. What does recursion tree method reveal quickly?
A273. It reveals whether work is dominated by root, leaves, or all levels.

Q274. Why is recursion tree method used before formal proof?
A274. It provides intuition for a candidate asymptotic bound.

Q275. Give one simple recursion-tree example.
A275. T(n) = 2T(n/2) + n has n cost per level across log n levels.

Q276. How does recursion tree help compare recurrences?
A276. It exposes branching factor and per-level work differences.

Q277. What is a common misunderstanding about recursion tree?
A277. Leaf-level cost is often ignored, giving incomplete totals.

Q278. How is recursion tree connected to case analysis?
A278. Unbalanced splits change tree height and worst-case cost.

Q279. How is recursion tree linked to asymptotic notation?
A279. Summed level costs are simplified to asymptotic classes.

Q280. Mention one exam point about recursion tree.
A280. Clearly state tree height before final summation.

Q281. What is the Master Theorem?
A281. Master Theorem gives asymptotic bounds for recurrences of form T(n)=aT(n/b)+f(n).

Q282. State one key property of the Master Theorem.
A282. It compares f(n) with n^(log_b a) to classify growth.

Q283. What does Master Theorem reduce in analysis effort?
A283. It avoids full expansion for many divide-and-conquer recurrences.

Q284. Why is Master Theorem important in Unit 1?
A284. It is a standard tool for solving recursive design complexities.

Q285. Give one simple Master Theorem example.
A285. T(n)=2T(n/2)+n falls in Case 2 and is Theta(n log n).

Q286. How does Master Theorem help compare algorithms?
A286. It gives quick closed-form growth for comparable recurrences.

Q287. What is a common misunderstanding about Master Theorem?
A287. Students apply it to recurrences that do not match required form.

Q288. How is Master Theorem connected to case analysis?
A288. Its own Case 1, 2, and 3 classify recurrence behavior.

Q289. How is Master Theorem linked to asymptotic notation?
A289. The final result is directly expressed as Theta, O, or Omega.

Q290. Mention one exam point about Master Theorem.
A290. Verify regularity condition before using Case 3.

Q291. What are algorithm design paradigms?
A291. Design paradigms are general strategy patterns for constructing algorithms.

Q292. State one key property of design paradigms.
A292. They guide problem decomposition and solution structure.

Q293. What does a design paradigm influence most?
A293. It strongly influences both correctness reasoning and complexity.

Q294. Why are design paradigms studied in Unit 1?
A294. They provide a framework to choose suitable algorithmic approaches.

Q295. Give one simple example of a design paradigm.
A295. Divide-and-conquer solves a problem by recursively solving subproblems.

Q296. How do design paradigms help compare solutions?
A296. They explain why different strategies yield different growth rates.

Q297. What is a common misunderstanding about paradigms?
A297. No single paradigm is best for all problem types.

Q298. How are design paradigms connected to case analysis?
A298. Strategy choice changes best, average, and worst-case behavior.

Q299. How are design paradigms linked to asymptotic analysis?
A299. Each paradigm induces characteristic recurrence or iterative cost patterns.

Q300. Mention one exam point about design paradigms.
A300. Justify paradigm choice using problem structure and complexity tradeoffs.
