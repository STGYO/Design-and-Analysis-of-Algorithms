# Case Study Based Questions

Q1. A college portal must sort 50,000 student marks and preserve tie order by registration time. Model the problem formally.
A1. Input is a list of records containing mark, registration timestamp, and student id. Output is records sorted by mark while preserving original order for equal marks. This is a stable sorting requirement over composite records.
Q2. For the college portal case, choose one Unit 2 algorithm and justify your choice.
A2. Merge sort is suitable because it is stable and gives predictable performance on large datasets. Stability preserves tie order exactly as required. Its divide-and-conquer structure scales well for bulk result generation.
Q3. In the same portal case, discuss complexity and memory trade-off.
A3. Merge sort offers strong time behavior for large n with a clear recursion pattern. The main trade-off is extra temporary memory for merging steps. If memory is adequate, stability and predictability make this trade worthwhile.
Q4. Compare merge sort with quick sort for the portal requirement.
A4. Quick sort is often fast but is not naturally stable in common implementations. Merge sort naturally supports stability and consistent behavior across input patterns. Because tie-order preservation is mandatory, merge sort is safer.
Q5. Identify one implementation risk in the portal sorter and provide a fix.
A5. A risk is accidentally breaking stability during merge operations. The fix is to ensure equal keys are copied from the left subarray first and to add regression tests for tie-order cases. This guarantees correctness of rank lists.
Q6. An e-commerce engine ranks products by price and updates ranking hourly. Define input and output for this case.
A6. Input is a product list with id, price, and metadata from each update cycle. Output is products sorted by ascending or descending price for display and filtering. Correct ordering consistency is required across each batch.
Q7. Select a Unit 2 sorting algorithm for the e-commerce ranking engine.
A7. Quick sort is a strong option for in-memory hourly batches due to practical speed and low auxiliary memory. With randomized or median-like pivoting, average behavior is excellent. It fits repeated batch ranking workflows.
Q8. Explain time and space trade-offs for your product-ranking choice.
A8. Quick sort usually runs fast with in-place partitioning, reducing additional memory demand. However, poor pivots can hurt partition balance and increase recursion depth. Pivot strategy and fallback thresholds reduce this risk.
Q9. Compare quick sort and merge sort for the product engine.
A9. Merge sort provides stable and predictable behavior but uses more memory. Quick sort often gives better in-memory speed and lower auxiliary space. If tie stability is not strict, quick sort is typically preferred.
Q10. State one risk and mitigation for the product ranking pipeline.
A10. A key risk is worst-case partitioning on patterned price inputs. Mitigation includes random pivoting and switching to insertion sort for tiny partitions. Monitoring recursion depth in production is also useful.
Q11. A library must arrange accession numbers each day. Formulate the computational model.
A11. Input is a daily list of accession numbers and associated book records. Output is records ordered by accession number for catalog integration. The task is repeated sorting over moderate-size batches.
Q12. Choose an algorithm for the library accession task and justify.
A12. Insertion sort is practical if daily batch size is modest and data is nearly ordered from previous sessions. It has low overhead and performs well on near-sorted input. For larger random batches, merge sort may be better.
Q13. Discuss complexity trade-offs for this library scenario.
A13. Insertion sort can be efficient when few elements are displaced from correct positions. If disorder is high, element shifts increase and performance drops. Thus observed input pattern should guide method selection.
Q14. Compare insertion sort with selection sort for accession updates.
A14. Insertion sort adapts better to near-sorted data and usually runs faster in that case. Selection sort has predictable comparisons but does not exploit existing order. Therefore insertion sort is preferable for incremental daily updates.
Q15. Mention one coding risk and a correction strategy.
A15. A common risk is incorrect inner-loop boundaries while shifting records. The correction is to enforce loop invariants and test with edge cases like minimum insertion at index zero. Unit tests should include already sorted and reverse data.
Q16. A hospital desk searches patient IDs in an unsorted emergency queue. Model the search problem.
A16. Input is an unsorted list of patient IDs updated in real time. Output is whether a target ID exists and its current position if found. This is an online unsorted search task.
Q17. Choose a Unit 2 search algorithm and justify for the hospital queue.
A17. Linear search is appropriate because the queue is unsorted and frequently changing. It requires no preprocessing and supports immediate lookup. For short to moderate queue lengths, this is operationally practical.
Q18. Explain cost trade-offs in this emergency search setup.
A18. Linear search may inspect many entries in worst cases, especially near tail misses. However, it avoids sorting overhead and supports instant updates. In high-pressure real-time queues, simplicity can outweigh asymptotic speed.
Q19. Compare linear search and binary search for the hospital case.
A19. Binary search is faster per query but requires sorted, stable indexing. The emergency queue changes continuously, making maintained sorting expensive. Therefore linear search is the realistic choice.
Q20. Give one risk and mitigation for patient lookup reliability.
A20. Risk arises from duplicate or malformed IDs causing false matches. Mitigation includes ID normalization and validation before search, plus returning all matching positions when duplicates exist. Logging failed lookups helps audit quality.
Q21. A railway timetable module maintains a sorted train-number list for queries. Define the problem model.
A21. Input is a sorted array of train numbers with optional update batches. Output is fast membership and position lookup for user queries. This is repeated search on ordered data.
Q22. Select one algorithm for the railway lookup and justify.
A22. Binary search is ideal because the list is maintained in sorted order. Each query narrows the range quickly and returns answer with few comparisons. This supports high query throughput.
Q23. Discuss complexity and maintenance trade-offs for railway lookup.
A23. Query performance is excellent under sorted storage, but updates must preserve order. If updates are frequent, insertion cost in arrays can be high. Batch updates followed by rebuild can balance this trade-off.
Q24. Compare binary search with BST-based lookup for this module.
A24. Binary search on array is cache-friendly and simple for mostly static data. BST supports dynamic updates more naturally but has pointer overhead and shape dependence unless balanced. Static timetables favor arrays with binary search.
Q25. Identify one implementation pitfall and fix.
A25. A pitfall is boundary mismanagement that misses first or last element. The fix is robust low-high updates and targeted tests for edge positions. Overflow-safe midpoint computation should also be used.
Q26. An exam office stores roll numbers in sorted order and performs many lookups. Formulate input/output.
A26. Input is an ordered roll-number list with occasional appended records. Output is rapid retrieval of roll presence and index for administrative tasks. The core operation is repeated search on sorted data.
Q27. Choose an algorithm for exam roll-number indexing.
A27. Binary search is the appropriate choice because of frequent lookups on sorted entries. It scales well for large student lists. Implementation is straightforward and reliable.
Q28. Explain trade-offs for this indexing decision.
A28. Search is fast, but maintaining sorted order after arbitrary updates can cost time. If updates are mostly batched, this maintenance is manageable. Overall query gain dominates in exam operations.
Q29. Compare binary search indexing with linear scan indexing.
A29. Linear scan is easy but slow under heavy query load. Binary search dramatically reduces checks per query in large arrays. For exam systems with repeated lookups, binary search is clearly superior.
Q30. State one risk and remedy in roll-number index maintenance.
A30. Risk appears when duplicate roll numbers enter the list due to data-entry errors. Remedy is uniqueness validation during ingestion and duplicate reporting before index publication. This keeps lookup semantics unambiguous.
Q31. A sales team computes matrix-based region totals daily. Model this computational task.
A31. Input is two compatible matrices representing factors such as units and rates. Output is their matrix product for aggregated analytics. The task repeats on business data of varying dimensions.
Q32. Choose between classical and Strassen multiplication for this sales case.
A32. For moderate matrix sizes and strict numerical simplicity, classical multiplication is usually preferred. Strassen becomes useful at larger sizes where reduced multiplication count offsets overhead. Threshold-based switching is practical.
Q33. Explain complexity and overhead trade-offs in matrix multiplication choice.
A33. Classical method is simple and has low constant overhead per operation. Strassen reduces asymptotic multiplication count but adds block sums, recursion, and memory pressure. Practical performance depends on matrix size and implementation quality.
Q34. Compare divide-and-conquer matrix multiplication with merge-sort-style divide-and-conquer.
A34. Both split problems recursively, but combine logic differs: matrix multiplication combines arithmetic blocks, while merge sort combines ordered lists. Matrix methods are arithmetic-heavy, whereas merge sort is comparison-and-copy oriented. Each highlights domain-specific combine costs.
Q35. Mention one risk and mitigation for matrix analytics implementation.
A35. Risk includes block-index errors during recursive splitting and combining. Mitigation is strong dimension checks, tested helper routines, and verification against a trusted classical implementation. Numerical test cases should include edge sizes.
Q36. An inventory system tracks item codes in a bounded integer range. Define input and output.
A36. Input is a large list of item codes where values lie within a known small range. Output is items sorted by code for restocking and reporting. Key-range boundedness is an explicit property.
Q37. Choose an algorithm for this inventory case and justify.
A37. Counting sort is ideal because bounded integer keys match its assumptions. It avoids expensive comparisons and can process large batches quickly. It also supports stable ordering when implemented correctly.
Q38. Discuss cost trade-offs for inventory key-range sorting.
A38. Counting sort gains speed from direct indexing by key, but needs memory proportional to range size. If range remains small and fixed, this memory cost is predictable. For very wide sparse ranges, advantage drops.
Q39. Compare counting sort with quick sort for inventory processing.
A39. Quick sort is general and in-place but does not exploit bounded keys directly. Counting sort can be faster and simpler for small integer ranges. Inventory code constraints make counting sort the better fit.
Q40. State one implementation risk and fix for inventory sorting.
A40. A risk is incorrect offset handling when minimum key is not zero. The fix is normalization by subtracting minimum key during count indexing and adding it back during reconstruction. This prevents index errors.
Q41. A gaming leaderboard refresh service updates ranks every minute. Model the ranking problem.
A41. Input is a stream snapshot of player scores and ids at refresh time. Output is sorted leaderboard with deterministic tie handling. The system values fast repeated ranking and consistency.
Q42. Select an algorithm for leaderboard refresh and justify.
A42. Quick sort is suitable for frequent in-memory reordering with good average speed. If strict tie stability is required, merge sort is safer. Choice depends on whether memory or stability is the primary requirement.
Q43. Explain complexity and operational trade-off for minute-level refresh.
A43. Quick sort gives strong practical speed with low extra memory but can vary by pivot quality. Merge sort gives predictable behavior but uses additional memory each cycle. Operational monitoring should validate latency targets.
Q44. Compare quick sort and counting sort for leaderboards.
A44. Counting sort is attractive only if score range is small and bounded. Leaderboards often have wider or evolving score ranges, reducing counting sort suitability. Quick or merge methods are generally more robust.
Q45. Provide one risk mitigation plan for leaderboard ranking.
A45. Risk includes inconsistent tie ordering across refresh cycles, confusing users. Mitigation is explicit secondary key ordering or stable sort policy and deterministic comparator tests. This ensures repeatable visible ranks.
Q46. A campus database uses BST indexing for student IDs. Define the model.
A46. Input is dynamic insert, search, and delete operations on student IDs over time. Output is correct membership responses and ordered traversal reports when needed. Data structure must support ongoing updates.
Q47. Choose a Unit 2 structure/algorithm for this campus index and justify.
A47. BST indexing is appropriate because it naturally supports dynamic ordered operations. Search and updates follow key-directed paths, and inorder traversal gives sorted listing. It is more update-friendly than fixed sorted arrays.
Q48. Discuss complexity trade-offs for BST-based campus indexing.
A48. Operation speed depends heavily on tree shape; balanced shape keeps paths short, skewed shape slows operations. Random insertion patterns often behave reasonably, but worst patterns can degrade. Periodic balancing or balanced BST variants improve consistency.
Q49. Compare BST indexing and binary-search-on-array indexing for campus data.
A49. Array indexing with binary search gives fast queries on static data but costly insertions/deletions. BST supports updates naturally without shifting large blocks. Dynamic campus records usually favor tree-based indexing.
Q50. Identify one risk in BST index maintenance and a remedy.
A50. A critical risk is incorrect deletion handling for two-child nodes, which can corrupt ordering. Remedy is using tested predecessor/successor replacement logic with comprehensive case-based tests. Regular inorder validation can detect structural errors early.
