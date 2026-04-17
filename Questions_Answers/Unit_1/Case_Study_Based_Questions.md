# Case Study Based Questions

Q1. A university library stores one million sorted accession IDs and must answer student lookup queries quickly. How should the problem be modeled using Unit 1 principles?
A1. The input is a sorted list of accession IDs and a target ID per query. The output is either the matching position or a not-found indicator. Because the data is sorted, divide-and-conquer search is a natural design paradigm. Performance should be measured by query time growth with database size and by memory overhead.

Q2. In the same library system, justify a suitable algorithm and explain why it is correct.
A2. Binary search is suitable because each comparison eliminates half of the remaining search space. Correctness follows from the invariant that the target, if present, always remains inside the maintained interval. The interval shrinks deterministically and eventually terminates at success or failure. This satisfies definiteness, finiteness, and correctness criteria from Unit 1.

Q3. Analyze best, average, and worst behavior of the library lookup system and comment on tradeoffs.
A3. Best case occurs when the middle element matches immediately, giving constant-level effort. Average and worst cases require repeated halving and grow logarithmically with input size. Space use is constant for iterative implementation and grows with recursion depth in recursive form. The tradeoff is minimal memory with very strong query scalability.

Q4. Compare binary search and linear search for the library lookup case from a design paradigm viewpoint.
A4. Linear search follows a brute-force paradigm and checks elements sequentially. Binary search follows divide-and-conquer and exploits sorted structure to cut search space rapidly. For large catalogs, divide-and-conquer gives far better growth. Brute force may only be acceptable when data is unsorted or very small.

Q5. Identify practical risks in this library case and suggest fixes while preserving Unit 1 analysis discipline.
A5. A major risk is receiving unsorted updates, which silently breaks correctness assumptions. The fix is to enforce sorted-order validation during data refresh and define this as a precondition. Another risk is inconsistent query formatting, which should be normalized before search. Performance logging should track query-size trends to confirm expected asymptotic behavior.

Q6. A campus portal checks whether a student roll number appears in a daily attendance register. Model this as a Unit 1 case study.
A6. Input is an attendance list and a roll number query; output is present or absent. If the list is unsorted, the natural baseline is linear scan. If sorted order is maintained, divide-and-conquer lookup becomes possible. Case analysis should include both data-order scenarios for fair comparison.

Q7. Propose an algorithmic strategy for the attendance query and justify correctness.
A7. For unsorted daily records, linear search is correct because it checks every candidate until a match is found or list end is reached. Correctness is guaranteed by exhaustive inspection and deterministic stopping. For sorted archived records, binary search is preferable with interval invariants. The strategy can switch based on whether sortedness is guaranteed.

Q8. Derive performance interpretation for this attendance scenario under different cases.
A8. Linear scan has constant best case when the first element matches and linear worst case when absent or last. Binary search has logarithmic average and worst growth on sorted data. Extra preprocessing to keep sorted order may increase update time. This is a classic time-space and update-query tradeoff.

Q9. Compare two alternatives for attendance query service: always linear or sort-then-search.
A9. Always linear is simple and has no maintenance overhead but scales poorly for many queries. Sort-then-search costs extra during updates yet improves repeated query performance dramatically. If queries are frequent and updates are infrequent, sorting plus fast search is better. If updates dominate, brute-force querying may remain acceptable.

Q10. State implementation risks and mitigation for the attendance case.
A10. One risk is mixing sorted and unsorted data sources, causing unpredictable behavior. Another is duplicate roll numbers due to data-entry errors. Mitigation includes validation rules, periodic integrity checks, and explicit algorithm preconditions in documentation. Monitoring best, average, and worst response trends helps detect drift from expected complexity.

Q11. An online test platform ranks scores and repeatedly queries top-k cutoffs. Model this with Unit 1 concepts.
A11. Input is a list of scores with repeated cutoff queries; output is threshold values or rank positions. The problem combines preprocessing and repeated search operations. Design should consider whether sorting once can reduce long-run query cost. Performance measurement must include both preparation time and per-query time.

Q12. Recommend an algorithmic approach and justify correctness for the ranking case.
A12. A practical approach is to sort scores once, then answer each query by indexed access or binary-style boundary search. Correctness depends on preserving sorted order and consistent ranking definition. Once sorted, query logic is deterministic and verifiable. This approach aligns with divide-and-conquer reasoning for lookup operations.

Q13. Analyze case-based complexity and tradeoffs for this ranking workflow.
A13. Preprocessing has higher one-time cost, while each query becomes much faster afterward. Best and worst query behavior stays stable because structure is already organized. Memory overhead is small if sorting is in place, larger if auxiliary arrays are used. The tradeoff favors preprocessing when query volume is high.

Q14. Compare brute-force per-query scanning with preprocess-and-query strategy.
A14. Brute-force scanning repeats linear work for every query and scales poorly with heavy traffic. Preprocess-and-query pays setup cost once and reduces recurring cost significantly. As workload grows, asymptotic advantage of preprocessing dominates. This demonstrates how paradigm choice depends on operation frequency profile.

Q15. List risks and controls for maintaining ranking correctness and performance.
A15. Frequent score updates can invalidate sorted structure and query assumptions. Controls include scheduled re-sorting, incremental maintenance policies, and update-version tags. Another risk is inconsistent tie-handling rules, which should be formalized. Performance dashboards should separate setup time from query time to avoid misleading conclusions.

Q16. A hospital token system stores patient IDs and repeatedly checks token existence at counters. Model this as a Unit 1 study.
A16. Input is a token list and lookup requests from multiple counters; output is found or not found status. The core task is search under real-time constraints. If data remains sorted by token number, divide-and-conquer methods are effective. If not, brute-force search is baseline but less scalable.

Q17. Suggest a correct algorithm design for hospital token lookup.
A17. Maintain tokens in sorted order and use binary search for each counter lookup. Correctness follows from preserved ordering and interval-reduction logic. The algorithm terminates after finite comparisons and returns exact membership status. If sortedness is violated, fallback to full scan with explicit warning should be defined.

Q18. Explain best, average, and worst behavior for this hospital case.
A18. Best case occurs when the first midpoint check succeeds. Average and worst cases grow logarithmically with token count in sorted mode. In unsorted fallback, worst case becomes linear due to full scan. This comparison highlights the value of maintaining data-order invariants.

Q19. Compare two design options: strict sorted maintenance vs ad-hoc unsorted inserts.
A19. Strict sorted maintenance increases insertion effort but preserves fast lookup guarantees. Ad-hoc unsorted inserts reduce update effort but degrade search performance significantly. For counter-heavy systems with many lookups, strict maintenance is usually superior. The choice should be guided by measured update-to-query ratio.

Q20. Mention risks and mitigations for algorithm reliability in the token system.
A20. Concurrency can cause stale reads if updates and lookups overlap without control. Mitigate using synchronized update windows or versioned snapshots. Another risk is duplicate token assignment, requiring validation before insertion. Periodic audit of lookup latency helps confirm expected complexity behavior.

Q21. A municipal office processes citizen IDs and must classify requests as urgent or normal before service. Frame this with Unit 1 design ideas.
A21. Input is a stream of requests with priority attributes; output is categorized processing order. The algorithm must be definite, finite, and efficient under daily load. Case analysis should consider low-load and peak-load periods separately. Time-space tradeoff appears when buffering and indexing are introduced.

Q22. Propose and justify an algorithmic approach for request classification.
A22. Use a deterministic rule-based pass that scans each incoming request once and places it into one of two queues. Correctness follows from exhaustive single-pass classification under clearly defined priority rules. The method is simple to verify and easy to implement reliably. It also supports predictable growth analysis.

Q23. Analyze complexity and tradeoff in this civic-service classification case.
A23. A single-pass classifier has linear time with respect to number of requests and requires additional queue space. Best and worst cases remain similar because each request is still examined. If memory is constrained, in-place tagging can reduce space at some operational cost. The tradeoff is between queue clarity and memory usage.

Q24. Compare one-pass deterministic classification with repeated rescanning approach.
A24. One-pass classification processes each request once and scales predictably. Repeated rescanning revisits elements and can inflate runtime under heavy load. As input grows, repeated scans show worse practical and asymptotic behavior. Deterministic single-pass design is preferable for service reliability.

Q25. State operational risks and fixes for this municipal case.
A25. Ambiguous priority rules can cause inconsistent outputs across operators. The fix is a formal rule table with test scenarios for edge conditions. Another risk is queue overflow during peaks, requiring capacity planning and monitoring. Performance logs should report throughput by load range to validate assumptions.

Q26. A weather center stores daily temperature logs and answers range-summary queries. Model this case in Unit 1 terms.
A26. Input is a sequence of daily readings and summary query bounds; output is computed summary over the requested range. The design challenge is balancing preprocessing with repeated query speed. Case analysis should reflect occasional queries versus heavy analytical workloads. Performance measures include update cost, query cost, and memory footprint.

Q27. Suggest an algorithmic strategy and justify correctness for weather summaries.
A27. Build cumulative summaries once, then answer each range query by combining two stored checkpoints. Correctness follows from additive decomposition of contiguous ranges. The approach is deterministic and verifiable with small examples. It shifts effort from query time to preprocessing time.

Q28. Derive complexity interpretation and tradeoffs for this weather workload.
A28. Preprocessing is linear in number of readings, while each query becomes near-constant effort. Space increases due to stored cumulative values. For many queries, this tradeoff is favorable and improves responsiveness. For very few queries, direct scanning may be simpler.

Q29. Compare direct per-query scan and precomputed-summary design.
A29. Direct scan performs linear work for every query and is easy to code. Precomputed summaries require initial setup and extra memory but drastically reduce repeated query time. As query volume rises, the precomputed method becomes superior. This is a textbook time-space tradeoff.

Q30. Identify risks and controls for the weather-summary system.
A30. Missing or corrected historical entries can invalidate precomputed structures. Controls include rebuild triggers and version tracking after data edits. Another risk is inconsistent unit handling, requiring normalization at ingestion. Monitoring query latency over dataset growth confirms scalability goals.

Q31. A banking audit team checks whether suspicious transaction IDs appear in historical logs. Model the algorithm problem.
A31. Input is a large transaction-ID log and a suspicious-ID list; output is presence status and position metadata. The core operation is repeated membership testing. If logs are indexed or sorted, divide-and-conquer lookup is efficient. Otherwise baseline brute-force scanning applies with higher cost.

Q32. Recommend and justify a correct algorithm for this audit case.
A32. Maintain sorted transaction IDs and apply binary-style lookup for each suspicious ID. Correctness follows from interval invariants and deterministic narrowing. Every query either finds the ID or proves absence after finite steps. This method supports reliable and explainable audit reporting.

Q33. Analyze best, average, and worst behavior with tradeoff notes for the audit workflow.
A33. Best case occurs with early match near the chosen midpoint; typical and worst behavior remains logarithmic in sorted mode. In unsorted mode, worst behavior becomes linear per query. Building and maintaining sorted structures adds update overhead. The tradeoff favors sorted structures when audit query volume is high.

Q34. Compare unsorted scan approach versus sorted-lookup approach for audit checks.
A34. Unsorted scan is easy but expensive when many suspicious IDs must be checked repeatedly. Sorted lookup reduces repeated query cost significantly at the expense of maintenance discipline. For compliance operations with frequent checks, sorted lookup is more scalable. The comparison is driven by long-run workload, not one-time effort.

Q35. Mention risks and mitigation for this banking case.
A35. Inconsistent transaction formatting can create false negatives in lookup. Mitigate through canonical ID normalization before indexing and querying. Data-latency between ingestion and search index is another risk, addressed by synchronization policy. Periodic reconciliation tests maintain correctness assurance.

Q36. A timetable office must detect duplicate room-time allocations quickly each day. Model this using Unit 1 analysis terms.
A36. Input is a daily list of room-time entries; output is duplicate-conflict indicators. The essential operation is repeated membership or conflict checking over growing data. Deterministic representation of room-time keys is required for definiteness. Performance should be evaluated under both sparse and peak scheduling days.

Q37. Propose an algorithm and justify correctness for duplicate detection.
A37. Use a single pass that records each room-time key and flags a conflict when the key appears again. Correctness follows from exhaustive processing and immediate duplicate recognition. The algorithm is finite and unambiguous for every entry. Its behavior is easy to validate with constructed edge cases.

Q38. Explain complexity behavior and tradeoffs in the timetable scenario.
A38. A single-pass design gives linear growth with number of entries and needs additional key-storage space. Best and worst cases are similar because each entry is still inspected once. Space can be reduced with compressed encoding at some processing overhead. This illustrates practical time-space balance.

Q39. Compare repeated pairwise checking with single-pass key recording.
A39. Pairwise checking revisits many combinations and scales poorly as entries increase. Single-pass key recording avoids redundant comparisons and scales better. Asymptotically and practically, single pass is superior for daily operations. Pairwise methods are suitable only for very tiny datasets.

Q40. State implementation risks and preventive actions for timetable conflict checks.
A40. A key risk is inconsistent key construction across modules, which misses true conflicts. Enforce a shared key-format function and validation tests. Another risk is stale data from partial updates, addressed by atomic data refresh. Daily metrics should track conflict-check runtime against input size.

Q41. A retailer tracks product IDs and runs frequent stock-existence checks during sales events. Frame the problem for Unit 1 study.
A41. Input is the stock-ID collection and high-frequency lookup requests; output is in-stock or missing status. This is a search-focused workload under burst traffic. Algorithm choice should prioritize predictable response scaling. Case analysis must consider peak-event load as worst-case operating condition.

Q42. Recommend a suitable algorithm and justify correctness for sales-event lookup.
A42. Keep product IDs ordered and apply binary search per query for fast bounded lookup. Correctness is guaranteed by ordered-interval reasoning and deterministic termination. The approach maintains stable response under traffic spikes. It also aligns with theoretical performance guarantees required in critical operations.

Q43. Analyze complexity and tradeoffs for this retail lookup case.
A43. Query time grows logarithmically when ordered structure is preserved, while maintenance operations may require additional effort. In unsorted fallback, lookup cost grows linearly and can hurt peak responsiveness. Memory overhead is low for iterative lookup, slightly higher with recursive forms. The main tradeoff is update convenience versus query scalability.

Q44. Compare always-linear lookup and order-maintained lookup for retail bursts.
A44. Always-linear lookup may work at low volume but degrades sharply during sales bursts. Order-maintained lookup incurs maintenance discipline yet preserves fast query growth. For burst-heavy environments, the long-run advantage of ordered lookup is clear. The decision should be validated with workload-based measurement.

Q45. Mention risks and controls for maintaining algorithm guarantees in retail lookup.
A45. Rapid catalog updates can break ordering guarantees if not controlled. Controls include batch insertion with periodic reorder verification and rollback on failed checks. Another risk is duplicate IDs due to integration issues, handled by uniqueness validation. Service dashboards should monitor latency percentiles versus input growth.

Q46. A transport office stores route codes and answers passenger route-code verification requests. Model this case with Unit 1 concepts.
A46. Input is route-code data and user queries; output is valid-route confirmation status. The problem is repeated search under service-time expectations. Algorithm design should define input validity and deterministic output behavior. Performance reporting should include best, average, and worst lookup behavior.

Q47. Propose a correct strategy and explain why it is valid for route verification.
A47. Use sorted route-code storage with divide-and-conquer lookup for each request. Correctness follows because each comparison preserves the candidate interval where a valid code can exist. The interval shrinks until match or exhaustion, ensuring finite termination. This gives both correctness and scalable performance.

Q48. Derive complexity interpretation and discuss tradeoffs for the route office.
A48. Sorted lookup provides logarithmic growth in average and worst service effort, with minimal extra memory for iterative handling. If sorting is not maintained, linear scanning raises query time significantly. Maintaining order adds update complexity but improves passenger-facing responsiveness. This tradeoff favors sorted design when queries are frequent.

Q49. Compare two alternatives for this transport office: sorted lookup versus unsorted scan.
A49. Sorted lookup requires discipline in data maintenance and initial organization. Unsorted scan is simpler to maintain but scales poorly with route database expansion. For long-term service reliability, sorted lookup offers better asymptotic behavior. Unsorted scan remains a temporary fallback strategy.

Q50. Identify practical risks and mitigation steps for route-code verification service.
A50. Key risks include stale route updates, inconsistent code formats, and partial data synchronization across counters. Mitigations are standardized code normalization, atomic update propagation, and periodic correctness audits. Another important control is monitoring query latency against data size to validate expected growth. These steps preserve both correctness and performance guarantees from Unit 1.
