# Very Short Answer Questions

Q1. What is selection sort?
A1. Selection sort repeatedly picks the smallest remaining element and places it at the next sorted position.
Q2. What is the main idea of selection sort?
A2. It grows a sorted prefix by selecting one minimum element in each pass.
Q3. What input suits selection sort?
A3. It suits small datasets where simplicity matters more than speed.
Q4. What is one advantage of selection sort?
A4. It performs very few swaps compared to many other simple sorts.
Q5. What is one limitation of selection sort?
A5. Its running time is slow for large inputs.
Q6. Give one simple example of selection sort.
A6. Sorting marks [40, 10, 30] by placing 10 first, then 30, then 40.
Q7. When is selection sort preferred?
A7. It is preferred when memory is tight and input size is very small.
Q8. What output property is expected from selection sort?
A8. It returns elements in fully sorted order.
Q9. What common mistake occurs in selection sort?
A9. A common mistake is swapping inside the inner loop instead of after finding the minimum.
Q10. Name one application of selection sort.
A10. It is used in teaching basic sorting logic.
Q11. What is bubble sort?
A11. Bubble sort repeatedly compares adjacent elements and swaps them if they are in the wrong order.
Q12. What is the main idea of bubble sort?
A12. Larger elements move toward the end in each pass through repeated adjacent swaps.
Q13. What input suits bubble sort?
A13. It suits tiny or nearly sorted lists with an early-stop check.
Q14. What is one advantage of bubble sort?
A14. It is very easy to implement and debug.
Q15. What is one limitation of bubble sort?
A15. It makes many comparisons and becomes slow on large arrays.
Q16. Give one simple example of bubble sort.
A16. For [3, 1, 2], it swaps 3 and 1, then 3 and 2, giving [1, 2, 3].
Q17. When is bubble sort preferred?
A17. It is preferred mainly for introductory learning and tiny data.
Q18. What output property is expected from bubble sort?
A18. The final sequence is sorted from smallest to largest.
Q19. What common mistake occurs in bubble sort?
A19. A common mistake is forgetting to reduce the inner-loop range after each pass.
Q20. Name one application of bubble sort.
A20. It is used for classroom demonstrations of swap-based sorting.
Q21. What is insertion sort?
A21. Insertion sort builds a sorted part by inserting each new element into its correct place.
Q22. What is the main idea of insertion sort?
A22. It keeps a sorted prefix and inserts the next key by shifting larger elements.
Q23. What input suits insertion sort?
A23. It suits small arrays and nearly sorted data.
Q24. What is one advantage of insertion sort?
A24. It is adaptive and performs well when data is already almost sorted.
Q25. What is one limitation of insertion sort?
A25. It can require many shifts on reverse-ordered input.
Q26. Give one simple example of insertion sort.
A26. In [5, 2, 4], 2 is inserted before 5, then 4 is inserted between 2 and 5.
Q27. When is insertion sort preferred?
A27. It is preferred for short input segments or as a base case inside faster sorts.
Q28. What output property is expected from insertion sort?
A28. It outputs a correctly sorted sequence.
Q29. What common mistake occurs in insertion sort?
A29. A common mistake is inserting before finishing all required right shifts.
Q30. Name one application of insertion sort.
A30. It is used in hybrid sorting algorithms for small partitions.
Q31. What is counting sort?
A31. Counting sort sorts integers by counting how many times each key value appears.
Q32. What is the main idea of counting sort?
A32. It uses frequency counts and positions instead of direct key comparisons.
Q33. What input suits counting sort?
A33. It suits integer keys with a reasonably small known range.
Q34. What is one advantage of counting sort?
A34. It can be very fast for bounded key ranges.
Q35. What is one limitation of counting sort?
A35. It uses extra memory proportional to the key range.
Q36. Give one simple example of counting sort.
A36. For keys [2, 1, 2, 0], counts become c0=1, c1=1, c2=2 and output is [0, 1, 2, 2].
Q37. When is counting sort preferred?
A37. It is preferred when key values are dense and range is not large.
Q38. What output property is expected from counting sort?
A38. It returns keys in sorted order and can preserve equal-key order.
Q39. What common mistake occurs in counting sort?
A39. A common mistake is allocating a count array smaller than the maximum key.
Q40. Name one application of counting sort.
A40. It is used as a subroutine in radix sort.
Q41. What is linear search?
A41. Linear search checks elements one by one until the target is found or input ends.
Q42. What is the main idea of linear search?
A42. It performs a sequential scan without needing sorted data.
Q43. What input suits linear search?
A43. It suits small or unsorted collections.
Q44. What is one advantage of linear search?
A44. It is simple and works on any order of data.
Q45. What is one limitation of linear search?
A45. It may inspect many elements in large inputs.
Q46. Give one simple example of linear search.
A46. To find 7 in [4, 7, 9], compare 4 then 7 and stop.
Q47. When is linear search preferred?
A47. It is preferred when data size is small or one-time search is needed.
Q48. What output property is expected from linear search?
A48. It reports target position if found, otherwise not found.
Q49. What common mistake occurs in linear search?
A49. A common mistake is not handling the not-found case after loop completion.
Q50. Name one application of linear search.
A50. It is used for simple lookup in short lists.
Q51. What is binary search?
A51. Binary search finds a target in sorted data by repeatedly halving the search interval.
Q52. What is the main idea of binary search?
A52. It compares with the middle element and discards half of the remaining range.
Q53. What input suits binary search?
A53. It suits sorted arrays or sorted lists with index access.
Q54. What is one advantage of binary search?
A54. It requires very few checks even for large sorted arrays.
Q55. What is one limitation of binary search?
A55. It requires data to be sorted before searching.
Q56. Give one simple example of binary search.
A56. In [2, 4, 6, 8], target 6 is found by checking middle values.
Q57. When is binary search preferred?
A57. It is preferred for repeated search queries on sorted data.
Q58. What output property is expected from binary search?
A58. It returns the correct index of the target or a not-found result.
Q59. What common mistake occurs in binary search?
A59. A common mistake is updating low and high incorrectly, causing an infinite loop.
Q60. Name one application of binary search.
A60. It is used in dictionary lookup and ordered database indexing.
Q61. What is merge sort?
A61. Merge sort is a divide-and-conquer sort that splits data and merges sorted halves.
Q62. What is the main idea of merge sort?
A62. It recursively divides until small parts, then combines them in sorted order.
Q63. What input suits merge sort?
A63. It suits large datasets where predictable performance is desired.
Q64. What is one advantage of merge sort?
A64. Its running behavior is consistently efficient across input patterns.
Q65. What is one limitation of merge sort?
A65. It needs additional memory for merging arrays.
Q66. Give one simple example of merge sort.
A66. [4, 1, 3, 2] splits into [4,1] and [3,2], then merges to [1,2,3,4].
Q67. When is merge sort preferred?
A67. It is preferred for stable sorting and linked-list sorting.
Q68. What output property is expected from merge sort?
A68. It outputs a fully sorted list while preserving equal-key order.
Q69. What common mistake occurs in merge sort?
A69. A common mistake is copying remaining elements incorrectly after one subarray ends.
Q70. Name one application of merge sort.
A70. It is used in external sorting of very large files.
Q71. What is quick sort?
A71. Quick sort is a divide-and-conquer sort that partitions data around a pivot.
Q72. What is the main idea of quick sort?
A72. It places the pivot and recursively sorts left and right partitions.
Q73. What input suits quick sort?
A73. It suits in-memory arrays where average performance is important.
Q74. What is one advantage of quick sort?
A74. It is often very fast in practice with good pivot choice.
Q75. What is one limitation of quick sort?
A75. Poor pivot selection can lead to very slow behavior.
Q76. Give one simple example of quick sort.
A76. Using pivot 5 in [8, 5, 2] gives [2, 5, 8] after partitioning and recursion.
Q77. When is quick sort preferred?
A77. It is preferred for array sorting when memory overhead should stay low.
Q78. What output property is expected from quick sort?
A78. It returns elements in sorted order after recursive partitioning.
Q79. What common mistake occurs in quick sort?
A79. A common mistake is including the pivot again in recursive calls.
Q80. Name one application of quick sort.
A80. It is widely used in high-performance library sort implementations.
Q81. What is the partition step in quick sort?
A81. Partition rearranges elements so smaller ones go before the pivot and larger ones after it.
Q82. What is the main idea of the partition step in quick sort?
A82. It creates two regions around a pivot in one scan.
Q83. What input suits the partition step in quick sort?
A83. It suits any unsorted subarray during quick sort recursion.
Q84. What is one advantage of the partition step in quick sort?
A84. It places the pivot in its final position immediately.
Q85. What is one limitation of the partition step in quick sort?
A85. Bad pivot handling can create highly uneven partitions.
Q86. Give one simple example of the partition step in quick sort.
A86. For [4, 1, 3] with pivot 3, output may become [1, 3, 4].
Q87. When is the partition step in quick sort preferred?
A87. It is used every time quick sort processes a subarray.
Q88. What output property is expected from the partition step in quick sort?
A88. All left-part elements are not greater than pivot and all right-part elements are not smaller.
Q89. What common mistake occurs in the partition step in quick sort?
A89. A common mistake is wrong pointer movement that skips elements.
Q90. Name one application of the partition step in quick sort.
A90. It is used in quickselect for order statistics.
Q91. What is the merge step in merge sort?
A91. The merge step combines two sorted subarrays into one sorted array.
Q92. What is the main idea of the merge step in merge sort?
A92. It repeatedly picks the smaller front element from two sorted lists.
Q93. What input suits the merge step in merge sort?
A93. It suits two already sorted sequences.
Q94. What is one advantage of the merge step in merge sort?
A94. It produces a fully sorted combined output in one linear pass.
Q95. What is one limitation of the merge step in merge sort?
A95. It usually needs extra temporary storage.
Q96. Give one simple example of the merge step in merge sort.
A96. Merging [1,4] and [2,3] gives [1,2,3,4].
Q97. When is the merge step in merge sort preferred?
A97. It is used after recursively sorting left and right halves.
Q98. What output property is expected from the merge step in merge sort?
A98. The merged result is sorted and complete.
Q99. What common mistake occurs in the merge step in merge sort?
A99. A common mistake is forgetting to append leftover elements from one side.
Q100. Name one application of the merge step in merge sort.
A100. It is used in inversion counting methods.
Q101. What is the divide and conquer approach?
A101. Divide and conquer solves a problem by dividing it, solving parts, and combining results.
Q102. What is the main idea of the divide and conquer approach?
A102. It reduces a big task into smaller similar tasks recursively.
Q103. What input suits the divide and conquer approach?
A103. It suits problems that can be split into independent subproblems.
Q104. What is one advantage of the divide and conquer approach?
A104. It often leads to efficient and structured algorithms.
Q105. What is one limitation of the divide and conquer approach?
A105. Recursive overhead can hurt performance for tiny inputs.
Q106. Give one simple example of the divide and conquer approach.
A106. Merge sort and binary search are classic examples.
Q107. When is the divide and conquer approach preferred?
A107. It is preferred when combine cost is manageable and splitting is natural.
Q108. What output property is expected from the divide and conquer approach?
A108. It yields a correct global solution assembled from local solutions.
Q109. What common mistake occurs in the divide and conquer approach?
A109. A common mistake is defining an incorrect base case.
Q110. Name one application of the divide and conquer approach.
A110. It is used in fast multiplication and sorting algorithms.
Q111. What is a recurrence relation?
A111. A recurrence relation expresses a problem size in terms of smaller problem sizes.
Q112. What is the main idea of a recurrence relation?
A112. It models recursive algorithm cost as a mathematical dependency.
Q113. What input suits a recurrence relation?
A113. It suits algorithms that call themselves on smaller inputs.
Q114. What is one advantage of a recurrence relation?
A114. It helps estimate runtime systematically.
Q115. What is one limitation of a recurrence relation?
A115. It may be hard to solve exactly for complex forms.
Q116. Give one simple example of a recurrence relation.
A116. Merge sort cost can be written as two half-size costs plus merge work.
Q117. When is a recurrence relation preferred?
A117. It is preferred during analysis of recursive divide-and-conquer algorithms.
Q118. What output property is expected from a recurrence relation?
A118. It provides growth behavior of time or space usage.
Q119. What common mistake occurs in a recurrence relation?
A119. A common mistake is omitting the non-recursive combine term.
Q120. Name one application of a recurrence relation.
A120. It is used to analyze merge sort and binary search complexity.
Q121. What is the recursion tree method?
A121. The recursion tree method expands recursive calls level by level to sum total work.
Q122. What is the main idea of the recursion tree method?
A122. It visualizes cost at each level and adds them from root to leaves.
Q123. What input suits the recursion tree method?
A123. It suits recurrences with regular split patterns.
Q124. What is one advantage of the recursion tree method?
A124. It gives intuitive insight into where most computation happens.
Q125. What is one limitation of the recursion tree method?
A125. It can be cumbersome for irregular recurrences.
Q126. Give one simple example of the recursion tree method.
A126. For merge sort, each level contributes similar total work.
Q127. When is the recursion tree method preferred?
A127. It is preferred for quick estimation before formal proof.
Q128. What output property is expected from the recursion tree method?
A128. It yields an asymptotic total by summing level costs.
Q129. What common mistake occurs in the recursion tree method?
A129. A common mistake is counting an incorrect number of levels.
Q130. Name one application of the recursion tree method.
A130. It is used in algorithm-analysis classes for divide-and-conquer recurrences.
Q131. What is the substitution method?
A131. The substitution method proves a guessed bound for a recurrence using induction.
Q132. What is the main idea of the substitution method?
A132. It assumes a bound and verifies it holds for all smaller sizes.
Q133. What input suits the substitution method?
A133. It suits recurrences where a reasonable bound guess is available.
Q134. What is one advantage of the substitution method?
A134. It provides rigorous proof of upper or lower bounds.
Q135. What is one limitation of the substitution method?
A135. Finding the right initial guess can be difficult.
Q136. Give one simple example of the substitution method.
A136. One can prove merge sort grows proportionally to n times log n by induction.
Q137. When is the substitution method preferred?
A137. It is preferred when exact proof is needed after informal estimation.
Q138. What output property is expected from the substitution method?
A138. It confirms asymptotic bounds with clear assumptions.
Q139. What common mistake occurs in the substitution method?
A139. A common mistake is ignoring base-case constants in the induction step.
Q140. Name one application of the substitution method.
A140. It is used to validate bounds from recursion-tree intuition.
Q141. What is the master method?
A141. The master method is a direct rule set for solving common divide-and-conquer recurrences.
Q142. What is the main idea of the master method?
A142. It compares recursive part growth with non-recursive work to determine total growth.
Q143. What input suits the master method?
A143. It suits standard recurrences with equal-size subproblems.
Q144. What is one advantage of the master method?
A144. It gives quick asymptotic results without full expansion.
Q145. What is one limitation of the master method?
A145. It does not apply to many irregular recurrence forms.
Q146. Give one simple example of the master method.
A146. It quickly solves the merge sort recurrence.
Q147. When is the master method preferred?
A147. It is preferred for textbook divide-and-conquer recurrences with fixed branching.
Q148. What output property is expected from the master method?
A148. It yields the asymptotic order of growth.
Q149. What common mistake occurs in the master method?
A149. A common mistake is comparing terms using the wrong case condition.
Q150. Name one application of the master method.
A150. It is used in fast runtime estimation during exam problems.
Q151. What is a binary search tree?
A151. A binary search tree is a binary tree where left keys are smaller and right keys are larger than each node.
Q152. What is the main idea of a binary search tree?
A152. It keeps ordered data in a linked structure for efficient updates and search.
Q153. What input suits a binary search tree?
A153. It suits dynamic sets needing frequent insert and lookup.
Q154. What is one advantage of a binary search tree?
A154. It supports ordered traversal naturally.
Q155. What is one limitation of a binary search tree?
A155. Performance degrades if the tree becomes highly skewed.
Q156. Give one simple example of a binary search tree.
A156. Root 8 with left child 3 and right child 10 is a valid BST.
Q157. When is a binary search tree preferred?
A157. It is preferred when both search and insertion are needed with order queries.
Q158. What output property is expected from a binary search tree?
A158. Inorder traversal returns keys in sorted order.
Q159. What common mistake occurs in a binary search tree?
A159. A common mistake is placing equal keys without a consistent side rule.
Q160. Name one application of a binary search tree.
A160. It is used in symbol tables and ordered maps.
Q161. What is BST insertion?
A161. BST insertion places a new key by following comparison directions from root to a null child.
Q162. What is the main idea of BST insertion?
A162. It preserves BST ordering while adding exactly one new node.
Q163. What input suits BST insertion?
A163. It suits incremental arrival of keys in a searchable set.
Q164. What is one advantage of BST insertion?
A164. It is straightforward and works without shifting array elements.
Q165. What is one limitation of BST insertion?
A165. Repeated sorted inserts can create a skewed tree.
Q166. Give one simple example of BST insertion.
A166. Inserting 6 into BST with root 8 and left child 4 places 6 as right child of 4.
Q167. When is BST insertion preferred?
A167. It is preferred in dynamic ordered dictionaries.
Q168. What output property is expected from BST insertion?
A168. Tree order property remains valid after insertion.
Q169. What common mistake occurs in BST insertion?
A169. A common mistake is forgetting to link the new node to its parent.
Q170. Name one application of BST insertion.
A170. It is used when building a BST index from streamed values.
Q171. What is BST search?
A171. BST search follows left or right branches based on key comparison to find a target.
Q172. What is the main idea of BST search?
A172. It discards half-like regions of a tree path using ordering.
Q173. What input suits BST search?
A173. It suits tree-structured ordered datasets.
Q174. What is one advantage of BST search?
A174. It can be fast when the tree is reasonably balanced.
Q175. What is one limitation of BST search?
A175. It may become slow in a highly unbalanced tree.
Q176. Give one simple example of BST search.
A176. To find 12 from root 10, move right, then compare again until found.
Q177. When is BST search preferred?
A177. It is preferred when repeated ordered lookups are needed with updates.
Q178. What output property is expected from BST search?
A178. It returns the node containing the key or reports absence.
Q179. What common mistake occurs in BST search?
A179. A common mistake is stopping early when one child is null without checking equality first.
Q180. Name one application of BST search.
A180. It is used in set membership testing in tree-based containers.
Q181. What is BST deletion?
A181. BST deletion removes a node while preserving ordering rules.
Q182. What is the main idea of BST deletion?
A182. It handles leaf, one-child, and two-child cases separately.
Q183. What input suits BST deletion?
A183. It suits dynamic structures where keys are removed often.
Q184. What is one advantage of BST deletion?
A184. It supports removal without shifting large memory blocks.
Q185. What is one limitation of BST deletion?
A185. The two-child case is more complex and error-prone.
Q186. Give one simple example of BST deletion.
A186. Deleting a leaf node simply disconnects it from its parent.
Q187. When is BST deletion preferred?
A187. It is preferred in mutable ordered sets.
Q188. What output property is expected from BST deletion?
A188. The BST property remains valid after node removal.
Q189. What common mistake occurs in BST deletion?
A189. A common mistake is not reconnecting child links after replacing a deleted node.
Q190. Name one application of BST deletion.
A190. It is used in maintaining dynamic ranking tables.
Q191. What is BST inorder traversal?
A191. BST inorder traversal visits left subtree, node, then right subtree.
Q192. What is the main idea of BST inorder traversal?
A192. It uses BST order to output keys from smallest to largest.
Q193. What input suits BST inorder traversal?
A193. It suits situations needing sorted listing of tree keys.
Q194. What is one advantage of BST inorder traversal?
A194. It gives sorted output without extra sorting.
Q195. What is one limitation of BST inorder traversal?
A195. It still visits every node, so it is not selective for single-key search.
Q196. Give one simple example of BST inorder traversal.
A196. For root 2 with children 1 and 3, inorder output is 1, 2, 3.
Q197. When is BST inorder traversal preferred?
A197. It is preferred when generating ordered reports from a BST.
Q198. What output property is expected from BST inorder traversal?
A198. Keys appear in nondecreasing order.
Q199. What common mistake occurs in BST inorder traversal?
A199. A common mistake is visiting the root before the left subtree.
Q200. Name one application of BST inorder traversal.
A200. It is used to export sorted data from tree indexes.
Q201. What is BST preorder traversal?
A201. BST preorder traversal visits node, then left subtree, then right subtree.
Q202. What is the main idea of BST preorder traversal?
A202. It records root-first structure of the tree.
Q203. What input suits BST preorder traversal?
A203. It suits tasks that rebuild the same tree shape later.
Q204. What is one advantage of BST preorder traversal?
A204. It is useful for tree serialization with structure markers.
Q205. What is one limitation of BST preorder traversal?
A205. It does not output keys in sorted order.
Q206. Give one simple example of BST preorder traversal.
A206. For root 2 with children 1 and 3, preorder output is 2, 1, 3.
Q207. When is BST preorder traversal preferred?
A207. It is preferred for copying or storing tree structure.
Q208. What output property is expected from BST preorder traversal?
A208. Each parent appears before its descendants.
Q209. What common mistake occurs in BST preorder traversal?
A209. A common mistake is swapping preorder with inorder visit order.
Q210. Name one application of BST preorder traversal.
A210. It is used in expression-tree and index-tree serialization routines.
Q211. What is BST postorder traversal?
A211. BST postorder traversal visits left subtree, right subtree, then node.
Q212. What is the main idea of BST postorder traversal?
A212. It processes children before parent.
Q213. What input suits BST postorder traversal?
A213. It suits tasks that free or delete a tree safely.
Q214. What is one advantage of BST postorder traversal?
A214. It naturally supports bottom-up processing.
Q215. What is one limitation of BST postorder traversal?
A215. It does not provide sorted output.
Q216. Give one simple example of BST postorder traversal.
A216. For root 2 with children 1 and 3, postorder output is 1, 3, 2.
Q217. When is BST postorder traversal preferred?
A217. It is preferred during safe node deallocation.
Q218. What output property is expected from BST postorder traversal?
A218. Every node appears after its descendants.
Q219. What common mistake occurs in BST postorder traversal?
A219. A common mistake is printing parent before finishing both subtrees.
Q220. Name one application of BST postorder traversal.
A220. It is used to delete entire tree structures in memory.
Q221. What is stable sorting?
A221. Stable sorting preserves the original order of records with equal keys.
Q222. What is the main idea of stable sorting?
A222. It keeps tie elements in their previous relative sequence.
Q223. What input suits stable sorting?
A223. It suits multi-key records where earlier key order must be retained.
Q224. What is one advantage of stable sorting?
A224. It supports correct multi-stage sorting workflows.
Q225. What is one limitation of stable sorting?
A225. Some stable methods need extra memory.
Q226. Give one simple example of stable sorting.
A226. If two students have equal marks, their input order remains unchanged after sorting by marks.
Q227. When is stable sorting preferred?
A227. It is preferred when sorting records by secondary and primary keys.
Q228. What output property is expected from stable sorting?
A228. Equal-key records keep their initial relative order.
Q229. What common mistake occurs in stable sorting?
A229. A common mistake is assuming every sorting algorithm is stable by default.
Q230. Name one application of stable sorting.
A230. It is used in database result ordering with tie preservation.
Q231. What is in-place sorting?
A231. In-place sorting uses only a small extra amount of memory beyond the input array.
Q232. What is the main idea of in-place sorting?
A232. It rearranges elements mostly inside the same storage area.
Q233. What input suits in-place sorting?
A233. It suits memory-constrained environments.
Q234. What is one advantage of in-place sorting?
A234. It reduces extra memory usage significantly.
Q235. What is one limitation of in-place sorting?
A235. Some in-place methods are unstable or complex to implement.
Q236. Give one simple example of in-place sorting.
A236. Selection sort reorders elements within the original array.
Q237. When is in-place sorting preferred?
A237. It is preferred on embedded devices with limited RAM.
Q238. What output property is expected from in-place sorting?
A238. The final array is sorted with minimal auxiliary space.
Q239. What common mistake occurs in in-place sorting?
A239. A common mistake is using hidden temporary arrays that violate in-place intent.
Q240. Name one application of in-place sorting.
A240. It is used in low-memory data processing pipelines.
Q241. What is pivot choice?
A241. Pivot choice is the strategy for selecting the reference element in quick sort partitioning.
Q242. What is the main idea of pivot choice?
A242. A good pivot aims to create balanced partitions.
Q243. What input suits pivot choice analysis?
A243. It suits quick sort on varied data distributions.
Q244. What is one advantage of pivot choice?
A244. Proper pivot selection improves average quick sort speed.
Q245. What is one limitation of pivot choice?
A245. Bad pivot selection can cause very uneven recursion.
Q246. Give one simple example of pivot choice.
A246. Choosing middle or random index often works better than always choosing first element.
Q247. When is pivot choice preferred?
A247. It is considered whenever implementing or tuning quick sort.
Q248. What output property is expected from pivot choice?
A248. It should lead to balanced subproblems most of the time.
Q249. What common mistake occurs in pivot choice?
A249. A common mistake is fixed first-element pivot on already sorted input.
Q250. Name one application of pivot choice.
A250. It is used in performance-tuned quick sort libraries.
Q251. What is a balanced BST?
A251. A balanced BST keeps tree height relatively small compared to number of nodes.
Q252. What is the main idea of a balanced BST?
A252. It controls height growth so operations stay fast.
Q253. What input suits a balanced BST?
A253. It suits large dynamic datasets with frequent updates and searches.
Q254. What is one advantage of a balanced BST?
A254. Search, insert, and delete stay efficient even after many operations.
Q255. What is one limitation of a balanced BST?
A255. Maintaining balance needs extra logic such as rotations.
Q256. Give one simple example of a balanced BST.
A256. A tree with near-equal node counts in left and right subtrees is balanced.
Q257. When is a balanced BST preferred?
A257. It is preferred when predictable lookup performance is required.
Q258. What output property is expected from a balanced BST?
A258. Tree height stays low enough for efficient operations.
Q259. What common mistake occurs in a balanced BST?
A259. A common mistake is updating keys without rebalancing after structural changes.
Q260. Name one application of a balanced BST.
A260. It is used in ordered sets that must stay fast under heavy updates.
Q261. What is an unbalanced BST?
A261. An unbalanced BST is a tree where one side grows much deeper than the other.
Q262. What is the main idea of an unbalanced BST effect?
A262. High skew increases path length and slows operations.
Q263. What input suits unbalanced BST analysis?
A263. It suits insertion patterns like sorted key streams.
Q264. What is one advantage of an unbalanced BST?
A264. It can arise from a simple BST implementation without extra balancing overhead.
Q265. What is one limitation of an unbalanced BST?
A265. Operation time may degrade to near linear behavior.
Q266. Give one simple example of an unbalanced BST.
A266. Inserting 1,2,3,4 in order creates a chain-like right-skewed tree.
Q267. When is unbalanced BST behavior observed?
A267. It is observed when insertion order is highly structured and no balancing is applied.
Q268. What output property is expected from unbalanced BST behavior?
A268. Traversal order remains correct but operation speed declines.
Q269. What common mistake occurs with unbalanced BSTs?
A269. A common mistake is assuming BST performance is always fast regardless of shape.
Q270. Name one application of unbalanced BST analysis.
A270. It is used to justify self-balancing BST designs.
Q271. What is the sorting lower bound concept?
A271. It states comparison sorting cannot be faster than a logarithmic-factor growth over all inputs.
Q272. What is the main idea of the sorting lower bound concept?
A272. Decision-tree arguments limit how few comparisons can guarantee full ordering.
Q273. What input suits the sorting lower bound concept?
A273. It suits comparison-based sorting problems on arbitrary distinct keys.
Q274. What is one advantage of the sorting lower bound concept?
A274. It explains why some asymptotic improvements are impossible for comparison sorts.
Q275. What is one limitation of the sorting lower bound concept?
A275. It does not restrict non-comparison methods like counting sort under special key assumptions.
Q276. Give one simple example of the sorting lower bound concept.
A276. Merge sort matches the best possible asymptotic order among comparison sorts.
Q277. When is the sorting lower bound concept preferred?
A277. It is preferred when choosing realistic sorting goals.
Q278. What output property is expected from the sorting lower bound concept?
A278. It provides a theoretical performance floor for comparison sorting.
Q279. What common mistake occurs in the sorting lower bound concept?
A279. A common mistake is applying it to all sorting algorithms without checking assumptions.
Q280. Name one application of the sorting lower bound concept.
A280. It is used to compare practical sorts against theoretical limits.
Q281. What is counting sort key range dependence?
A281. It means counting sort efficiency depends on how large the key range is.
Q282. What is the main idea of counting sort key range dependence?
A282. Time and memory grow with both input size and maximum key span.
Q283. What input suits counting sort key range dependence discussion?
A283. It suits integer datasets where key range can be measured.
Q284. What is one advantage of counting sort key range dependence?
A284. With small range, sorting can be very efficient.
Q285. What is one limitation of counting sort key range dependence?
A285. With huge sparse range, memory usage can become impractical.
Q286. Give one simple example of counting sort key range dependence.
A286. Sorting ages 0 to 120 is practical because the range is small.
Q287. When is counting sort key range dependence favorable?
A287. It is favorable when range size is near the number of records.
Q288. What output property is expected from counting sort key range dependence handling?
A288. Correct output is produced if count array fully covers the key range.
Q289. What common mistake occurs in counting sort key range dependence?
A289. A common mistake is forgetting to offset counts when minimum key is not zero.
Q290. Name one application of counting sort key range dependence.
A290. It is used in exam-score sorting where score range is fixed.
Q291. What is Strassen multiplication?
A291. Strassen multiplication is a divide-and-conquer matrix method that reduces multiplication count.
Q292. What is the main idea of Strassen multiplication?
A292. It combines submatrices through clever sums and differences before recursive multiplication.
Q293. What input suits Strassen multiplication?
A293. It suits large square matrices where overhead can be amortized.
Q294. What is one advantage of Strassen multiplication?
A294. It can be faster than classical multiplication for sufficiently large matrices.
Q295. What is one limitation of Strassen multiplication?
A295. It has higher constant overhead and numerical sensitivity in some settings.
Q296. Give one simple example of Strassen multiplication.
A296. A matrix can be split into four blocks and multiplied recursively with fewer block products.
Q297. When is Strassen multiplication preferred?
A297. It is preferred in advanced large-scale matrix computations.
Q298. What output property is expected from Strassen multiplication?
A298. It returns the same matrix product as classical multiplication.
Q299. What common mistake occurs in Strassen multiplication?
A299. A common mistake is incorrect block-addition signs in intermediate terms.
Q300. Name one application of Strassen multiplication.
A300. It is used in high-performance linear algebra systems for large matrices.
