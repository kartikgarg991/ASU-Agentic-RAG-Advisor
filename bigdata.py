import json

data = []

# ─────────────────────────────────────────────────────────────
# COURSES 1-10 already defined – add 11-20 here
# ─────────────────────────────────────────────────────────────

courses = [
  {
    "url": "https://catalog.asu.edu/course/cse/110",
    "label": "CSE 110 - Principles of Programming",
    "type": "Course",
    "content": """CSE 110: Principles of Programming is the foundational gateway course for all students pursuing a degree in Computer Science at Arizona State University's Fulton Schools of Engineering. This course introduces students to the fundamental concepts of programming using a modern, high-level programming language, typically Python or Java, depending on the semester and section. The primary goal is to help students develop computational thinking skills — the ability to break complex problems into smaller, manageable sub-problems and express solutions in a form that a computer can execute.

Prerequisites: There are no programming prerequisites for CSE 110. Students are expected to have completed high school mathematics through at least pre-calculus, and a concurrent enrollment in MAT 117 (College Algebra) or higher is strongly recommended. Students who are not confident in their mathematical background should consult with an academic advisor before enrolling.

Topics covered include: variables and data types, arithmetic and logical operators, conditional statements (if, elif, else), loops (for and while), functions and parameter passing, basic recursion, lists and arrays, string manipulation, file input and output, and an introduction to object-oriented programming concepts such as classes and objects. Students will also receive an introduction to debugging strategies, reading error messages, and writing test cases to verify program correctness.

Weekly Syllabus Overview:
Week 1: Course introduction, setting up the development environment (IDE installation, writing and running the first program).
Week 2: Variables, data types (int, float, string, boolean), and basic arithmetic operators.
Week 3: Input/output functions, type casting, and string formatting.
Week 4: Conditional statements — if, elif, else; boolean logic and compound conditions.
Week 5: Loops — while loops, loop control variables, infinite loops, and break statements.
Week 6: For loops, range(), and iterating over sequences.
Week 7: Functions — defining, calling, parameters, return values, and scope.
Week 8: Midterm exam review and midterm examination.
Week 9: Lists — creating, indexing, slicing, and common list operations.
Week 10: Nested loops and two-dimensional lists; intro to algorithms (searching and sorting).
Week 11: Strings — methods, formatting, immutability, and processing text.
Week 12: File I/O — reading and writing text files, error handling with try/except.
Week 13: Introduction to classes and objects; defining attributes and methods.
Week 14: Recursion — base cases, recursive calls, and tracing recursive programs.
Week 15: Review of course topics, final project presentations.
Week 16: Final exam.

Grading: Homework assignments (30%), Lab exercises (20%), Midterm exam (20%), Final exam (20%), Final project (10%). Students are expected to complete all assignments individually unless explicitly stated otherwise. Academic integrity is strictly enforced and all code submissions are run through plagiarism detection software.

This course is offered in both in-person and online (iCourse) formats. Successful completion of CSE 110 with a grade of C or better is required before advancing to CSE 205 or CSE 240. Students who fail to achieve a C or better will need to retake the course and may be eligible for the Grade Replacement Policy if applicable. The course is capped at 30 students per section for in-person delivery and 200 students for iCourse sections. Office hours are held five days per week across all teaching assistants combined, providing ample support for students who struggle. Students are strongly encouraged to attend the first week of class, as critical setup instructions for the development environment are covered and cannot easily be replicated from slides alone."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/205",
    "label": "CSE 205 - Object-Oriented Programming and Data Structures",
    "type": "Course",
    "content": """CSE 205: Object-Oriented Programming and Data Structures is a core second-year course in the Computer Science curriculum at Arizona State University. Building on the foundational programming skills acquired in CSE 110, this course provides a thorough and rigorous introduction to object-oriented programming (OOP) paradigms using Java, while simultaneously introducing essential data structures that form the backbone of efficient software development. Students emerge from this course with a deep understanding of how to design, implement, and analyze programs using object-oriented principles and fundamental data organization techniques.

Prerequisites: CSE 110 with a grade of C or better. Students who have equivalent programming experience in another language may petition for a prerequisite waiver, but should be prepared for the fast pace of the course, which assumes fluency in basic programming constructs. Concurrent enrollment in MAT 243 (Discrete Mathematical Structures) is strongly recommended, as concepts from discrete mathematics frequently appear in the analysis of algorithms and data structures discussed in the second half of the semester.

Course Content and Topics: The course begins with a review of Java syntax and quickly transitions into the core principles of OOP: encapsulation, inheritance, polymorphism, and abstraction. Students learn to design class hierarchies, implement interfaces, and use abstract classes. The second major component of the course covers fundamental data structures including arrays, singly and doubly linked lists, stacks, queues, binary trees, binary search trees, heaps, and hash tables. For each data structure, students learn to implement the structure from scratch in Java, analyze its time and space complexity using Big-O notation, and understand the real-world scenarios in which each structure is most appropriate.

Algorithm analysis is woven throughout the course. Students learn to write recurrence relations, analyze recursive algorithms, and apply the master theorem for divide-and-conquer algorithms. Sorting algorithms — including insertion sort, merge sort, quicksort, and heapsort — are implemented and analyzed in detail.

Weekly Syllabus Overview:
Week 1: Java review — classes, objects, constructors, methods, and access modifiers.
Week 2: Inheritance — extends keyword, method overriding, super keyword, and the Liskov Substitution Principle.
Week 3: Polymorphism, abstract classes, and interfaces — design by contract.
Week 4: Generics and the Java Collections Framework — ArrayList, LinkedList, HashMap, and TreeMap.
Week 5: Arrays — multi-dimensional arrays, array manipulation algorithms, and time complexity.
Week 6: Linked lists — singly linked list implementation, insertion, deletion, and traversal.
Week 7: Doubly linked lists and circular linked lists; comparison with arrays.
Week 8: Midterm exam.
Week 9: Stacks and queues — array-based and linked-list-based implementations; applications.
Week 10: Recursion deep dive — recursive data structures, recursive algorithms, backtracking.
Week 11: Binary trees — terminology, traversals (in-order, pre-order, post-order), and expression trees.
Week 12: Binary search trees — search, insert, delete, and BST properties.
Week 13: Heaps and priority queues — min-heap, max-heap, and heapsort.
Week 14: Hash tables — hash functions, collision resolution (chaining and open addressing), and load factor.
Week 15: Sorting algorithms review — merge sort, quicksort, radix sort, and comparison-based sorting lower bounds.
Week 16: Final exam.

Grading: Programming assignments (40%), Lab assignments (15%), Midterm exam (20%), Final exam (25%). Programming assignments involve implementing data structures and algorithms from scratch in Java and are graded by automated test suites. Students must achieve a minimum grade of C in this course to proceed to CSE 310 (Data Structures and Algorithms) or CSE 330 (Operating Systems). Academic integrity violations, including the use of AI code generation tools without instructor permission, are taken extremely seriously and may result in an XE grade — a punitive failing grade that is noted on the student's transcript."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/230",
    "label": "CSE 230 - Computer Organization and Assembly Language Programming",
    "type": "Course",
    "content": """CSE 230: Computer Organization and Assembly Language Programming introduces students to the low-level architecture of modern computers and the assembly language programming paradigm. This course bridges the gap between high-level programming and the actual hardware upon which software runs. Students gain an appreciation for how a computer executes programs at the machine level, how data is stored in memory, and how the CPU processes instructions. The course uses the MIPS or x86 architecture (depending on the semester) as the primary instructional platform.

Prerequisites: CSE 110 with a grade of C or better, and CSE 205 may be taken concurrently. A basic understanding of binary numbers is helpful but not required, as the course covers number systems in detail during the first two weeks. Students should be comfortable with basic algebra and Boolean logic.

Course Description: The course begins with an exploration of number systems — binary, octal, hexadecimal, and their interconversion. Students learn how integers and floating-point numbers are represented in binary using two's complement and IEEE 754 standards, respectively. The course then covers Boolean algebra, logic gates, and combinational circuits, providing a foundation for understanding how arithmetic operations are implemented in hardware using circuits like adders, multiplexers, and decoders.

The assembly language component teaches students to write programs using low-level instructions that map directly to machine code. Students learn about registers, memory addressing modes, the stack, and procedure call conventions. They write programs that manipulate data at the byte and word level, implement loops and conditionals using branch instructions, and call and return from subroutines. Debugging assembly programs using a simulator (such as MARS for MIPS or GDB for x86) is an essential skill developed throughout the course.

The second half of the course covers computer organization topics: the fetch-decode-execute cycle, instruction set architecture (ISA) design, pipelining, cache memory hierarchy, and an introduction to virtual memory. Students analyze the performance trade-offs involved in computer architecture decisions and learn to calculate instruction throughput, cache hit rates, and memory access times.

Weekly Syllabus:
Week 1: Number systems — binary, hexadecimal, two's complement, unsigned and signed integers.
Week 2: IEEE 754 floating-point representation; character encodings (ASCII, Unicode).
Week 3: Boolean algebra — truth tables, logic gates, De Morgan's laws, and simplification.
Week 4: Combinational circuits — adders, multiplexers, decoders, and ALUs.
Week 5: Introduction to MIPS assembly — registers, data movement instructions, and the MARS simulator.
Week 6: Arithmetic and logical instructions; assembly program structure and directives.
Week 7: Control flow in assembly — branches, jumps, and implementing conditionals and loops.
Week 8: Midterm exam.
Week 9: Procedures in MIPS — calling conventions, stack frames, and parameter passing.
Week 10: Arrays and strings in assembly — memory layout and address arithmetic.
Week 11: I/O and system calls in MIPS assembly.
Week 12: The fetch-decode-execute cycle; single-cycle CPU datapath and control.
Week 13: Pipelining — stages, data hazards, control hazards, and forwarding.
Week 14: Memory hierarchy — cache organization, direct-mapped vs. set-associative caches, replacement policies.
Week 15: Virtual memory — page tables, TLBs, and demand paging.
Week 16: Final exam and project demos.

Grading: Assembly programming labs (35%), Homework assignments (20%), Midterm exam (20%), Final exam (25%). Students are expected to use the provided simulator for labs and to submit assembly source files through the course management system. Successful completion of CSE 230 is required for CSE 330 (Operating Systems) and CSE 340 (Principles of Programming Languages), and is strongly recommended before taking CSE 360 (Software Engineering). Students who fail CSE 230 twice are encouraged to meet with an academic advisor to reassess their academic plan."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/240",
    "label": "CSE 240 - Introduction to Programming Languages",
    "type": "Course",
    "content": """CSE 240: Introduction to Programming Languages is a survey course designed to expose students to the breadth and diversity of programming language paradigms beyond the imperative and object-oriented styles emphasized in CSE 110 and CSE 205. By studying multiple languages and paradigms, students develop a deeper appreciation of the design decisions that go into programming language construction and gain the flexibility to select the most appropriate tool for a given computational task.

Prerequisites: CSE 110 and CSE 205, both with grades of C or better. Students should be comfortable writing programs in at least one object-oriented language (Java or Python) before enrolling.

Paradigms and Languages Covered: The course explores four major programming paradigms: imperative (C), object-oriented (C++), functional (Haskell or Scheme), and logic-based (Prolog). For each paradigm, students study the history and motivation behind the paradigm, its core concepts, and write non-trivial programs demonstrating mastery of the paradigm's strengths.

The C language component introduces students to manual memory management, pointers, pointer arithmetic, dynamic memory allocation with malloc/free, and undefined behavior. Understanding C is essential for systems programming, embedded systems, and operating systems development. The C++ component extends this knowledge with classes, operator overloading, templates, the Standard Template Library (STL), and C++ smart pointers for safer memory management.

The functional programming component, typically taught using Haskell or Scheme, introduces students to immutability, pure functions, higher-order functions (map, filter, fold/reduce), recursion as the primary control flow mechanism, and lazy evaluation. Students learn to think about computation as function application and composition rather than as a sequence of state-modifying statements. Concepts like lambda expressions and closures, which are increasingly important in modern languages like Python, JavaScript, and Java, are explored in depth here.

The logic programming component, taught using Prolog, introduces declarative programming, where the programmer specifies what should be true rather than how to compute it. Students write Prolog programs using facts, rules, and queries, and learn about unification and backtracking.

The course also includes a comparative analysis component where students evaluate languages based on criteria such as type systems (static vs. dynamic, strong vs. weak), compilation vs. interpretation, runtime models, and concurrency support. Students complete a language comparison paper at the end of the semester in which they evaluate two languages of their choice against a real-world use case.

Weekly Syllabus:
Week 1: Introduction to programming language paradigms; history of programming languages; syntax and semantics overview.
Week 2: C language — data types, pointers, and pointer arithmetic.
Week 3: C language — dynamic memory allocation, structs, and function pointers.
Week 4: C language — file I/O, preprocessor directives, and multi-file compilation with Makefiles.
Week 5: C++ — classes, constructors/destructors, operator overloading, and the Rule of Three.
Week 6: C++ — inheritance and polymorphism in C++; virtual functions and the vtable.
Week 7: C++ — templates, the STL (vector, map, set), and smart pointers.
Week 8: Midterm exam.
Week 9: Functional programming — introduction to Haskell; types, functions, and recursion.
Week 10: Functional programming — higher-order functions, list comprehensions, and pattern matching.
Week 11: Functional programming — type classes, monads (introduction), and lazy evaluation.
Week 12: Logic programming — Prolog facts, rules, and queries; unification and resolution.
Week 13: Logic programming — Prolog lists, arithmetic, and the cut operator.
Week 14: Language design comparison — type systems, scoping rules, and parameter passing strategies.
Week 15: Concurrency and parallel programming paradigms; overview of modern multi-paradigm languages (Rust, Kotlin, Swift).
Week 16: Final exam.

Grading: Programming assignments in each language (50%), Midterm (20%), Final exam (25%), Language comparison paper (5%). Students must complete at least one substantial project in each of the four paradigms to pass the course. Late assignments are penalized 10% per day and not accepted after five days."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/310",
    "label": "CSE 310 - Data Structures and Algorithms",
    "type": "Course",
    "content": """CSE 310: Data Structures and Algorithms is one of the most intellectually demanding and critically important courses in the ASU Computer Science curriculum. It serves as the primary gateway to upper-division coursework and is essential preparation for technical interviews at software companies ranging from startups to major technology firms. The course develops students' abilities to design efficient algorithms, select appropriate data structures for a given problem, and rigorously analyze algorithmic performance using mathematical tools.

Prerequisites: CSE 205 with a grade of C or better, and MAT 243 (Discrete Mathematical Structures) with a grade of C or better. These prerequisites are strictly enforced. Students without the mathematical maturity provided by discrete math will struggle significantly with the formal proofs and asymptotic analysis required throughout the course.

Core Content: The course begins with a rigorous treatment of asymptotic analysis — Big-O, Big-Omega, and Big-Theta notation — and teaches students to derive and compare the time and space complexity of algorithms using limit-based analysis, substitution method, recursion trees, and the master theorem. Students learn to prove algorithm correctness using loop invariants and induction.

Advanced data structures covered include AVL trees (self-balancing BSTs with rotation operations), Red-Black trees, B-trees, skip lists, disjoint sets with union-by-rank and path compression, Fibonacci heaps, and van Emde Boas trees. Each structure is analyzed for its worst-case, average-case, and amortized complexity.

Algorithm design paradigms form a major component of the course: greedy algorithms (activity selection, Huffman coding, minimum spanning trees via Kruskal's and Prim's algorithms), dynamic programming (matrix chain multiplication, longest common subsequence, 0/1 knapsack, all-pairs shortest paths via Floyd-Warshall), divide and conquer (merge sort, quicksort analysis, closest pair of points), and graph algorithms (BFS, DFS, topological sort, Bellman-Ford, Dijkstra's algorithm, and maximum flow via Ford-Fulkerson and Edmonds-Karp).

The course concludes with an introduction to computational complexity theory — the P vs. NP problem, NP-completeness, polynomial-time reductions, and a survey of important NP-complete problems (3-SAT, vertex cover, traveling salesman, subset sum). Students learn to prove a problem is NP-complete by reducing a known NP-complete problem to it in polynomial time.

Weekly Syllabus:
Week 1: Asymptotic notation — Big-O, Omega, Theta; worst-case, best-case, average-case analysis.
Week 2: Recurrences — substitution method, recursion trees, master theorem.
Week 3: Review of sorting — heapsort, merge sort, quicksort; lower bounds for comparison-based sorting; counting sort, radix sort.
Week 4: AVL trees — rotations, balance factor, insertion, deletion, and height analysis.
Week 5: Red-Black trees — properties, insertion, deletion, and amortized analysis.
Week 6: Augmenting data structures; order-statistic trees and interval trees.
Week 7: Hashing — universal hashing, perfect hashing, and amortized analysis of dynamic tables.
Week 8: Midterm exam.
Week 9: Greedy algorithms — activity selection, greedy choice property, and Huffman coding.
Week 10: Minimum spanning trees — Kruskal's and Prim's algorithms; disjoint sets with union-by-rank.
Week 11: Dynamic programming — memoization vs. tabulation, LCS, matrix chain, and optimal BST.
Week 12: Graph algorithms — BFS, DFS, topological sort, and strongly connected components (Tarjan's, Kosaraju's).
Week 13: Shortest paths — Dijkstra's, Bellman-Ford, Floyd-Warshall, and Johnson's algorithm.
Week 14: Network flow — Ford-Fulkerson, Edmonds-Karp, max-flow min-cut theorem, and applications.
Week 15: NP-completeness — P vs. NP, Cook-Levin theorem, polynomial reductions, and NP-hard problems.
Week 16: Final exam.

Grading: Problem sets (40%), Midterm exam (25%), Final exam (35%). Problem sets combine mathematical proofs with programming implementations in C++ or Java. This course is a prerequisite for CSE 412, CSE 420, CSE 450, CSE 460, and most other upper-division CS electives. Students who earn below a C must retake the course and cannot petition to waive the requirement."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/330",
    "label": "CSE 330 - Operating Systems",
    "type": "Course",
    "content": """CSE 330: Operating Systems is a comprehensive study of the principles and mechanisms underlying modern operating systems. Students gain a thorough understanding of how an operating system manages hardware resources and provides abstractions that allow application software to be written in a hardware-independent manner. The course emphasizes both conceptual understanding and hands-on implementation, with laboratory projects that involve modifying or extending a real operating system kernel — typically Linux or a teaching OS such as xv6.

Prerequisites: CSE 205 with C or better, CSE 230 with C or better. The concurrent or prior completion of CSE 310 is strongly recommended. Students must have a solid understanding of C programming, as all kernel-level projects are implemented in C.

Core Topics: The course begins with an overview of operating system structure — monolithic kernels, microkernels, layered systems, and virtual machines. Students then study process management in depth: process states and transitions, process control blocks (PCBs), context switching, and process creation and termination using fork(), exec(), and wait() system calls. Interprocess communication (IPC) mechanisms — pipes, message queues, shared memory, and sockets — are covered theoretically and implemented in lab projects.

CPU scheduling is a major topic, covering first-come-first-served (FCFS), shortest job first (SJF), round-robin, priority scheduling, multilevel feedback queues, and real-time scheduling algorithms (Earliest Deadline First, Rate Monotonic). Students analyze scheduling algorithms for metrics such as CPU utilization, throughput, turnaround time, waiting time, and response time.

Synchronization and concurrency receive extensive coverage: race conditions, critical sections, Peterson's solution, semaphores, mutexes, monitors, and condition variables. Classical synchronization problems — the producer-consumer problem, the readers-writers problem, and the dining philosophers problem — are studied and solved in depth. Deadlock is analyzed in terms of the four necessary conditions, resource-allocation graphs, deadlock detection, prevention, and avoidance using the Banker's Algorithm.

Memory management topics include logical vs. physical address spaces, contiguous memory allocation, segmentation, paging, page tables, multi-level page tables, the Translation Lookaside Buffer (TLB), and virtual memory concepts including demand paging, page fault handling, page replacement algorithms (FIFO, LRU, optimal, clock), thrashing, and working sets.

File systems are covered in depth: file concepts, access methods, directory structures, file system mounting, file sharing, and protection. Implementation details include allocation methods (contiguous, linked, indexed), free-space management, and the structure of the inode-based Unix File System (UFS) and the NTFS file system.

I/O systems conclude the course: hardware I/O mechanisms (polling, interrupts, DMA), I/O scheduling for disk drives (SSTF, SCAN, C-SCAN), RAID levels, and an introduction to storage systems and network file systems.

Weekly Syllabus:
Week 1: OS overview — history, roles, services, system calls, and OS structure types.
Week 2: Processes — PCB, process states, context switching, and system calls (fork, exec, wait).
Week 3: Threads — user-level vs. kernel-level threads, POSIX pthreads, and threading models.
Week 4: CPU scheduling algorithms — FCFS, SJF, round-robin, priority, and multilevel feedback queues.
Week 5: Process synchronization — race conditions, critical sections, and Peterson's solution.
Week 6: Synchronization tools — semaphores, mutexes, monitors, and condition variables.
Week 7: Classical synchronization problems — producer-consumer, readers-writers, dining philosophers.
Week 8: Midterm exam.
Week 9: Deadlock — conditions, detection, prevention, avoidance, and Banker's Algorithm.
Week 10: Memory management — address binding, contiguous allocation, paging, and segmentation.
Week 11: Virtual memory — demand paging, page fault handling, and page replacement algorithms.
Week 12: Virtual memory advanced — thrashing, working-set model, and memory-mapped files.
Week 13: File systems — structure, allocation methods, directory implementation, and journaling.
Week 14: I/O systems — hardware I/O interfaces, device drivers, and disk scheduling algorithms.
Week 15: Virtualization and cloud computing — hypervisors and containerization concepts.
Week 16: Final exam and kernel project demonstrations.

Grading: Kernel programming projects (40%), Homework/problem sets (20%), Midterm exam (20%), Final exam (20%). Lab projects are completed in pairs and graded on correctness, performance, and code quality. Office hours are held by both the instructor and TAs multiple times per week."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/340",
    "label": "CSE 340 - Principles of Programming Languages",
    "type": "Course",
    "content": """CSE 340: Principles of Programming Languages provides a rigorous theoretical and practical examination of programming language design, implementation, and semantics. While CSE 240 surveys different language paradigms from a user's perspective, CSE 340 goes deeper into the formal foundations of programming languages — how they are described, parsed, interpreted, and compiled. Students who complete this course understand not only how to use programming languages effectively, but how languages themselves work at a fundamental level.

Prerequisites: CSE 205 with C or better, CSE 230 with C or better, and MAT 243 with C or better. The theoretical content of this course requires a solid background in discrete mathematics, formal languages, and automata theory. Students who have not taken a formal languages course should review basic concepts in regular expressions, context-free grammars, and finite automata before the semester begins.

Syntax and Parsing: The course begins with the formal description of programming language syntax using Backus-Naur Form (BNF) and Extended BNF (EBNF). Students learn how context-free grammars (CFGs) are used to specify the syntactic structure of programs and how parse trees and abstract syntax trees (ASTs) represent the hierarchical structure of programs. Lexical analysis using regular expressions and finite automata is covered, followed by top-down parsing (recursive descent parsing, LL(k) grammars) and bottom-up parsing (LR parsing, LALR parsing). Students use tools such as Flex and Bison (or ANTLR) to generate lexers and parsers automatically from grammar specifications.

Semantics: Three approaches to formal semantics are studied. Operational semantics defines the meaning of programs by describing how they execute step-by-step on an abstract machine. Denotational semantics assigns mathematical meanings (denotations) to programs using domain theory and semantic functions. Axiomatic semantics uses logical assertions (preconditions and postconditions) and Hoare triples to reason about program correctness — this forms the basis of formal program verification.

Type Systems: A significant portion of the course is devoted to type theory. Students study static vs. dynamic typing, strong vs. weak typing, type inference (including Hindley-Milner type inference used in Haskell and ML), parametric polymorphism, subtype polymorphism, and type safety. The concept of type soundness — that a well-typed program cannot produce certain classes of errors — is explored formally through progress and preservation theorems.

Runtime Environments: Students learn how programming languages are implemented at runtime: activation records (stack frames), the runtime stack, heap management, parameter passing mechanisms (call-by-value, call-by-reference, call-by-name, call-by-need/lazy evaluation), and closures. The implementation of first-class functions and closures in functional languages is studied in detail.

Weekly Syllabus:
Week 1: Language design principles; history of programming languages; formal grammars review.
Week 2: Lexical analysis — regular expressions, finite automata, and lexer generation with Flex.
Week 3: Syntax — BNF/EBNF, parse trees, ASTs, and ambiguity resolution in grammars.
Week 4: Top-down parsing — recursive descent parsers and LL(k) grammars.
Week 5: Bottom-up parsing — shift-reduce parsing, LR(0), SLR, and LALR parsing tables.
Week 6: Semantic analysis — attribute grammars, symbol table construction, and scope analysis.
Week 7: Operational semantics — big-step and small-step operational semantics for a simple language.
Week 8: Midterm exam.
Week 9: Denotational semantics — domains, semantic functions, and fixed points.
Week 10: Axiomatic semantics — Hoare logic, preconditions, postconditions, and loop invariant generation.
Week 11: Type systems — type checking algorithms, type inference, and the Hindley-Milner algorithm.
Week 12: Type theory advanced — polymorphism, type classes, and type safety proofs (progress and preservation).
Week 13: Runtime environments — activation records, the stack, closures, and first-class functions.
Week 14: Garbage collection — reference counting, mark-and-sweep, generational GC, and incremental GC.
Week 15: Concurrency in programming languages — language-level concurrency models and memory models.
Week 16: Final exam and programming language implementation project demos.

Grading: Language implementation projects (45%), Homework (20%), Midterm (15%), Final exam (20%). The semester culminates in a project where students implement an interpreter or compiler for a small but non-trivial programming language of their own design, including lexer, parser, type checker, and interpreter or code generator."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/355",
    "label": "CSE 355 - Introduction to Theoretical Computer Science",
    "type": "Course",
    "content": """CSE 355: Introduction to Theoretical Computer Science is the mathematical core of the Computer Science curriculum at ASU, providing the formal theoretical foundations that underpin all of computing. This course explores the limits of computation — what can and cannot be computed by any computer, no matter how powerful — and the efficiency of computation — which problems can be solved in practical time and which are inherently intractable. The course is rigorous, abstract, and mathematically demanding, and it is widely regarded as one of the most intellectually rewarding courses in the CS program.

Prerequisites: MAT 243 (Discrete Mathematical Structures) with C or better, and CSE 205 with C or better. A strong mathematical background, including comfort with formal proofs by induction, contradiction, and construction, is absolutely essential. Students who struggle with mathematical proofs should take a proof-writing workshop or consult additional resources before enrolling.

Formal Languages and Automata Theory: The course begins with the three major classes of formal languages and the computational models that recognize them. Regular languages are defined using regular expressions and recognized by deterministic finite automata (DFAs) and nondeterministic finite automata (NFAs). The equivalence of DFAs and NFAs is proven via the subset construction algorithm. The Pumping Lemma for regular languages is developed and used to prove that certain languages (like the set of strings with equal numbers of a's and b's) are not regular. The Myhill-Nerode theorem provides an alternative characterization of regular languages via equivalence classes of strings.

Context-free languages (CFLs) are defined using context-free grammars (CFGs) and recognized by pushdown automata (PDAs). The Chomsky Normal Form (CNF) and the CYK parsing algorithm are covered. The Pumping Lemma for CFLs is used to show that languages like {a^n b^n c^n | n >= 1} are not context-free. The closure properties of regular and context-free languages — under union, concatenation, star, complementation, and intersection — are proven systematically.

Computability Theory: The course then turns to the most powerful model of computation: the Turing machine (TM). Students study deterministic and nondeterministic Turing machines, multi-tape Turing machines, and the Church-Turing thesis — the claim that Turing machines capture the intuitive notion of an algorithm. The halting problem is proven undecidable by a diagonalization argument, and Rice's Theorem is presented as a powerful generalization showing that all non-trivial semantic properties of Turing machines are undecidable. Reductions are used to prove additional languages undecidable: the acceptance problem, the emptiness problem for TMs, and many others.

Computational Complexity: The final major topic is computational complexity. Time complexity classes P (polynomial time) and NP (nondeterministic polynomial time) are defined precisely. The P vs. NP problem is introduced as the central open question in theoretical computer science. NP-completeness is defined via polynomial-time many-one reductions, and the Cook-Levin theorem (that SAT and 3-SAT are NP-complete) is proven or carefully stated. Students then learn to prove NP-completeness of other problems by reduction from known NP-complete problems. Space complexity (PSPACE, NPSPACE, L, NL) is introduced, and Savitch's theorem is proven.

Weekly Syllabus:
Week 1: Mathematical preliminaries — sets, relations, functions, proofs, and structural induction.
Week 2: Deterministic finite automata (DFAs) — formal definition, language recognition, and state minimization using the table-filling algorithm.
Week 3: Nondeterministic finite automata (NFAs) — equivalence with DFAs via the subset construction.
Week 4: Regular expressions and their equivalence with finite automata — Kleene's theorem.
Week 5: Pumping Lemma for regular languages; Myhill-Nerode theorem and its applications.
Week 6: Context-free grammars (CFGs) — derivations, parse trees, and ambiguity.
Week 7: Pushdown automata (PDAs); equivalence of CFGs and PDAs. CFL closure properties. Pumping Lemma for CFLs.
Week 8: Midterm exam.
Week 9: Turing machines — formal definition, variants (multi-tape, nondeterministic), and the Church-Turing thesis.
Week 10: Decidability — decidable and recognizable languages; the halting problem and diagonalization.
Week 11: Undecidability — many-one reductions, Rice's Theorem, and other undecidable problems.
Week 12: Complexity theory — time complexity classes, polynomial-time algorithms, and the class P.
Week 13: The class NP — nondeterministic polynomial time and certificate-based characterization.
Week 14: NP-completeness — Cook-Levin theorem, polynomial reductions, and important NP-complete problems.
Week 15: Space complexity — PSPACE, Savitch's theorem, PSPACE-complete problems (TQBF), and complexity hierarchy.
Week 16: Final exam.

Grading: Problem sets (50%), Midterm exam (20%), Final exam (30%). All graded work consists of mathematical proofs and formal problem solving. There are no programming assignments."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/360",
    "label": "CSE 360 - Introduction to Software Engineering",
    "type": "Course",
    "content": """CSE 360: Introduction to Software Engineering transitions students from individual programming exercises to the disciplined, team-based development of large, complex software systems. This course is a capstone-adjacent experience that teaches the processes, methodologies, tools, and professional skills needed to build software in real-world settings. Students work in teams of four to six members throughout the semester on a substantial software project that progresses through the full software development life cycle (SDLC).

Prerequisites: CSE 205 with a grade of C or better. Students should be comfortable working in at least one programming language (Java, Python, or C++) and have basic familiarity with version control (Git). Concurrent enrollment in CSE 310 is recommended but not required.

Software Development Life Cycle Models: The course begins with a survey of SDLC models — the Waterfall model, the Spiral model, the Rational Unified Process (RUP), Agile methodologies (Scrum, Kanban, Extreme Programming), and Lean development. Students compare and contrast the suitability of each model for different project types and organizational contexts. The remainder of the course primarily follows Agile/Scrum methodology in the team project.

Requirements Engineering: A major portion of the course is devoted to gathering, analyzing, and documenting software requirements. Students learn the difference between functional and non-functional requirements, how to conduct stakeholder interviews, how to write user stories and use cases, and how to model system behavior using UML diagrams — use case diagrams, activity diagrams, sequence diagrams, and class diagrams. Requirements validation, acceptance criteria, and traceability matrices are also covered in detail.

Software Design: Students study software architecture patterns — Model-View-Controller (MVC), layered architecture, microservices, event-driven architecture — and learn to apply SOLID principles (Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion) and common design patterns (Factory, Singleton, Observer, Strategy, Decorator, Adapter, Facade) to create maintainable, extensible software designs.

Implementation Practices: Version control workflows (Git Flow, trunk-based development), code review practices, coding standards, pair programming, and CI/CD pipelines using GitHub Actions or Jenkins are all covered and practiced.

Software Testing: Students learn the testing pyramid — unit tests, integration tests, and end-to-end tests. Test-Driven Development (TDD) is introduced. Black-box testing techniques (equivalence partitioning, boundary value analysis) and white-box testing (statement, branch, and path coverage) are studied. Students write comprehensive test plans and test suites for their team projects.

Weekly Syllabus:
Week 1: Introduction to software engineering; SDLC models overview and comparison.
Week 2: Agile methodologies — Scrum framework, roles (Product Owner, Scrum Master, Dev Team), ceremonies, and artifacts.
Week 3: Requirements engineering — user stories, acceptance criteria, use cases, and UML use case diagrams.
Week 4: UML modeling — class diagrams, sequence diagrams, activity diagrams, and component diagrams.
Week 5: Software architecture — MVC, layered architecture, microservices, and event-driven systems.
Week 6: Design patterns — Factory, Singleton, Observer, Strategy, and when to apply each.
Week 7: Version control with Git — branching strategies (Git Flow), merging, pull requests, and code reviews.
Week 8: Midterm exam; Sprint 1 review and retrospective.
Week 9: Software testing — unit testing with JUnit/pytest; TDD cycle (Red-Green-Refactor).
Week 10: Testing techniques — black-box testing, white-box testing, and integration testing strategies.
Week 11: CI/CD pipelines — GitHub Actions workflows, automated testing, and deployment pipelines.
Week 12: Code quality — static analysis tools (SonarQube, ESLint), refactoring techniques, and technical debt.
Week 13: Project management — Agile estimation (planning poker), velocity tracking, and burndown charts.
Week 14: Software ethics — ACM Code of Ethics, software licensing, accessibility standards, and data privacy.
Week 15: Final project presentations — Sprint 4 review, live demonstration, and stakeholder feedback.
Week 16: Final exam.

Grading: Team project (50%), Individual technical contributions tracked via Git (10%), Homework and quizzes (15%), Midterm (10%), Final exam (15%). Peer evaluations are collected after each sprint and influence individual project grades."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/412",
    "label": "CSE 412 - Database Management",
    "type": "Course",
    "content": """CSE 412: Database Management is a foundational upper-division elective that introduces students to the theory and practice of relational database systems. As virtually every modern application involves persistent data storage and retrieval, this course is among the most practically valuable in the CS curriculum. Students learn to design, implement, query, and administer relational databases, while also gaining exposure to emerging NoSQL and NewSQL database paradigms.

Prerequisites: CSE 205 and CSE 310, both with grades of C or better. Students should be comfortable with algorithmic thinking and data structures, as database internals involve complex algorithms for indexing, query processing, and concurrency control.

Relational Model and SQL: The course begins with E.F. Codd's relational model — relations, tuples, attributes, domains, keys (primary keys, foreign keys, candidate keys, superkeys), and functional dependencies. Students learn the relational algebra — selection, projection, join, union, difference, intersection, and division — as the theoretical foundation for SQL. SQL is then studied comprehensively: DDL (CREATE TABLE, ALTER TABLE, DROP TABLE), DML (SELECT, INSERT, UPDATE, DELETE), constraints, views, stored procedures, triggers, and transactions.

Advanced SQL topics include subqueries, correlated subqueries, window functions (RANK, DENSE_RANK, ROW_NUMBER, LAG, LEAD), recursive CTEs, and query optimization using EXPLAIN ANALYZE. Students use PostgreSQL as the primary database system throughout the course.

Database Design and Normalization: Students learn to design databases from scratch using Entity-Relationship (ER) diagrams, then translate ER designs to relational schemas. Normalization theory is studied rigorously: functional dependencies, Armstrong's axioms, closure of a set of attributes, canonical covers, and the first through fifth normal forms (1NF, 2NF, 3NF, BCNF, 4NF). Students learn to decompose relations into BCNF while preserving lossless joins and functional dependency preservation.

Indexing and Query Processing: The internals of a database management system are explored: B+ tree indexes (the standard database index structure), hash indexes, bitmap indexes, and when to use each. Query processing covers query execution plans, selection and projection algorithms, join algorithms (nested loop join, hash join, sort-merge join), and cost estimation. Query optimization using dynamic programming and heuristics is studied.

Transaction Management: ACID properties (Atomicity, Consistency, Isolation, Durability) are defined formally. Concurrency control algorithms — two-phase locking (2PL), strict 2PL, timestamp-based protocols, and multiversion concurrency control (MVCC, as used in PostgreSQL and MySQL InnoDB) — are studied in detail. Recovery algorithms (Write-Ahead Logging, ARIES) ensure database durability in the face of system crashes.

NoSQL Databases: The final weeks introduce NoSQL databases: document stores (MongoDB), key-value stores (Redis), column-family stores (Apache Cassandra), and graph databases (Neo4j). Students study the CAP theorem and BASE properties and compare NoSQL systems with relational databases for different application scenarios.

Weekly Syllabus:
Week 1: Introduction to databases; the relational model; ER diagrams.
Week 2: ER modeling — entities, relationships, attributes, cardinality constraints, and weak entities.
Week 3: Relational algebra — selection, projection, join, union, difference.
Week 4: SQL fundamentals — DDL, DML, constraints, and basic SELECT queries.
Week 5: Advanced SQL — joins, subqueries, aggregation, and grouping.
Week 6: Advanced SQL — window functions, CTEs, views, and triggers.
Week 7: Normalization — functional dependencies, 1NF through BCNF, and decomposition.
Week 8: Midterm exam.
Week 9: Database design — translating ER diagrams to relational schemas; design patterns.
Week 10: Indexing — B+ trees, hash indexes, and index selection strategies.
Week 11: Query processing — execution plans, join algorithms, and EXPLAIN ANALYZE in PostgreSQL.
Week 12: Transaction management — ACID properties, 2PL, and deadlock handling.
Week 13: Concurrency control — MVCC, serialization, and isolation levels (READ COMMITTED, REPEATABLE READ, SERIALIZABLE).
Week 14: Recovery — Write-Ahead Logging (WAL) and the ARIES recovery algorithm.
Week 15: NoSQL databases — MongoDB, Redis, Cassandra, Neo4j, and the CAP theorem.
Week 16: Final exam and database project presentations.

Grading: Homework and SQL assignments (30%), Database design and implementation project (30%), Midterm exam (20%), Final exam (20%). The semester project involves designing and implementing a full relational database application with a web or command-line interface, including proper normalization, indexing, and transaction management."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/420",
    "label": "CSE 420 - Computer Architecture",
    "type": "Course",
    "content": """CSE 420: Computer Architecture is an upper-division course that provides an in-depth study of the design and implementation of modern computer processors, memory systems, and interconnects. Building on the hardware fundamentals introduced in CSE 230, this course examines current and emerging processor microarchitectures, memory hierarchies, and parallel systems from a performance-oriented design perspective. Students develop the ability to reason about hardware performance trade-offs and apply this knowledge to writing hardware-efficient software.

Prerequisites: CSE 230 with C or better, CSE 310 with C or better. Students should have a solid understanding of digital logic, assembly language programming, and algorithm analysis before enrolling.

Instruction Set Architecture: The course begins with a comparative review of instruction set architectures (ISAs), contrasting RISC (ARM, RISC-V) and CISC (x86) designs. Students analyze the design principles of modern ISAs: orthogonality, addressing modes, instruction formats, and the role of the ISA as the hardware-software interface. The RISC-V ISA is used as the primary teaching ISA due to its simplicity and openness.

Pipelining and Hazards: Single-cycle and multi-cycle processor implementations are reviewed, followed by a detailed treatment of pipelining: the five-stage RISC pipeline (IF, ID, EX, MEM, WB), data hazards and forwarding, control hazards and branch prediction, and structural hazards. Advanced pipelining concepts — superpipelining, superscalar execution, and out-of-order execution — are introduced.

Out-of-Order Execution and Speculation: Modern high-performance processors use out-of-order execution to exploit instruction-level parallelism (ILP). Students study Tomasulo's algorithm, register renaming, the reorder buffer (ROB), reservation stations, and speculative execution. Branch prediction algorithms — static prediction, 2-bit saturating counters, gshare, and tournament predictors — are analyzed for accuracy and performance impact.

Memory Systems: The memory hierarchy is studied in depth: SRAM caches (direct-mapped, set-associative, fully associative), cache replacement policies (LRU, pseudo-LRU, PLRU), write policies (write-through vs. write-back), and cache coherence protocols for multiprocessor systems (MSI, MESI, MOESI protocols). DRAM organization (banks, rows, columns, tRAS, tCAS timings) and the DRAM access bottleneck are analyzed. Virtual memory, TLBs, and page table walks are revisited with emphasis on performance.

Parallel Architectures: The course concludes with parallel architectures: Flynn's taxonomy (SISD, SIMD, MIMD), symmetric multiprocessors (SMPs), cache coherence and memory consistency models (sequential consistency, TSO, release consistency), NUMA architectures, and GPU architectures. Students analyze the performance implications of Amdahl's Law and Gustafson's Law for parallel speedup.

Weekly Syllabus:
Week 1: ISA review — RISC vs. CISC; RISC-V ISA introduction and design principles.
Week 2: Single-cycle and multi-cycle processor design — datapath and control.
Week 3: Pipelining — the 5-stage RISC pipeline and pipeline diagrams.
Week 4: Pipeline hazards — data hazards, forwarding, load-use hazards, and stalls.
Week 5: Control hazards — branch prediction strategies and the branch prediction unit.
Week 6: Superscalar and out-of-order execution — ILP exploitation.
Week 7: Tomasulo's algorithm — register renaming, reservation stations, and the ROB.
Week 8: Midterm exam.
Week 9: Advanced branch prediction — gshare, tournament predictors, and indirect branch prediction.
Week 10: Cache design — direct-mapped, set-associative, and fully associative caches; replacement policies.
Week 11: Cache performance — miss penalty, AMAT, prefetching, and cache optimization techniques.
Week 12: Memory systems — DRAM internals, memory controllers, and memory-level parallelism.
Week 13: Cache coherence — MSI, MESI protocols, and directory-based coherence.
Week 14: Memory consistency models — sequential consistency, TSO, and relaxed models.
Week 15: GPU architecture — SIMT execution, warp scheduling, memory hierarchy, and CUDA programming model overview.
Week 16: Final exam and processor design project presentations.

Grading: Homework assignments (25%), Processor simulation projects (35%), Midterm exam (20%), Final exam (20%). Students complete a semester-long project using a cycle-accurate processor simulator (Gem5 or a custom simulator) to implement and evaluate architectural enhancements such as improved branch predictors, prefetchers, or cache replacement policies."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/450",
    "label": "CSE 450 - Design and Analysis of Algorithms",
    "type": "Course",
    "content": """CSE 450: Design and Analysis of Algorithms is an advanced upper-division course that extends the algorithmic foundations developed in CSE 310 to more complex and sophisticated algorithm design techniques, approximation algorithms, randomized algorithms, and advanced topics in algorithm engineering. This course is essential for students pursuing research, graduate study, or employment at top technology companies where deep algorithmic problem-solving is required.

Prerequisites: CSE 310 with C or better, CSE 355 with C or better. A strong mathematical background including probability theory is required. Students who have not taken a probability course (MAT 271 or equivalent) should review discrete probability before enrolling.

Advanced Algorithm Design: The course begins with a systematic review and extension of algorithm design paradigms from CSE 310: divide and conquer (with advanced examples such as Strassen's matrix multiplication and the FFT), greedy algorithms (with formal proofs of correctness using exchange arguments and potential functions), and dynamic programming (with advanced examples such as optimal binary search trees, the Viterbi algorithm, and sequence alignment).

Randomized Algorithms: A major new component of this course is randomized algorithms — algorithms that make random choices during execution to improve expected performance. Students study Las Vegas algorithms (always correct, expected polynomial time) and Monte Carlo algorithms (correct with high probability, always fast). Examples include randomized quicksort, randomized selection (finding the k-th smallest element in expected linear time), hashing with universal hash functions, randomized minimum cuts (Karger's algorithm), and primality testing (Miller-Rabin). Probabilistic analysis using expectations, variance, and Chernoff bounds is developed formally.

Approximation Algorithms: Since many important optimization problems are NP-hard, finding exact solutions in polynomial time is impossible (assuming P ≠ NP). Approximation algorithms find near-optimal solutions in polynomial time with a provable approximation ratio. Students study greedy approximation algorithms for set cover (achieving an O(log n) approximation), the 2-approximation for vertex cover, the traveling salesman problem approximation (Christofides' 1.5-approximation), load balancing, and facility location. The technique of LP relaxation and rounding is introduced for problems such as weighted set cover and MAX-SAT.

Parameterized Complexity: The course introduces the framework of parameterized complexity as an alternative to traditional polynomial-time algorithms for NP-hard problems. Fixed-parameter tractable (FPT) algorithms are studied for problems like vertex cover (Buss kernelization, bounded tree-width) and independent set parameterized by solution size.

Online Algorithms and Competitive Analysis: Online algorithms must make irrevocable decisions without knowledge of future inputs. Students study competitive analysis — comparing the performance of an online algorithm against an optimal offline algorithm — and analyze algorithms for online problems such as paging (the k-server problem, LRU vs. FIFO), ski rental, and online bipartite matching.

Weekly Syllabus:
Week 1: Review of asymptotic analysis and recurrence relations; Strassen's matrix multiplication.
Week 2: FFT and polynomial multiplication — divide and conquer at scale.
Week 3: Advanced greedy algorithms — exchange argument proofs and potential function analysis.
Week 4: Advanced dynamic programming — interval scheduling, seam carving, and sequence alignment.
Week 5: Randomized algorithms I — randomized quicksort, randomized selection, and probabilistic analysis.
Week 6: Randomized algorithms II — universal hashing, bloom filters, and skip lists.
Week 7: Randomized algorithms III — Karger's min-cut algorithm and random walks.
Week 8: Midterm exam.
Week 9: Approximation algorithms I — greedy approximation, set cover, and vertex cover.
Week 10: Approximation algorithms II — LP relaxation and rounding; MAX-SAT.
Week 11: Approximation algorithms III — TSP approximation, Christofides' algorithm, and PTAS.
Week 12: Parameterized complexity — FPT algorithms, kernelization, and tree-width.
Week 13: Online algorithms — competitive analysis, paging, and the k-server problem.
Week 14: Sublinear algorithms — streaming algorithms, sketching, and property testing.
Week 15: Algebraic algorithms — polynomial identity testing, primality testing, and integer factorization.
Week 16: Final exam and algorithm research project presentations.

Grading: Problem sets (45%), Midterm exam (25%), Final exam (30%). All problem sets require formal mathematical proofs. Students are expected to present solutions clearly, precisely, and concisely, using the vocabulary and techniques of algorithm analysis developed throughout the course."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/460",
    "label": "CSE 460 - Software Analysis and Design",
    "type": "Course",
    "content": """CSE 460: Software Analysis and Design is an advanced software engineering course that focuses on the systematic analysis of complex software systems and the principled application of design techniques at architectural and component scales. Building on the team development experience from CSE 360, this course equips students with the advanced modeling, analysis, and design skills required for senior-level software engineering roles in industry and for graduate study in software engineering.

Prerequisites: CSE 360 with C or better, CSE 310 with C or better. Students should have completed at least one substantial team software project and have experience with UML modeling tools (such as Lucidchart, draw.io, or PlantUML) and version control systems.

Formal Methods and Specification: The course begins with formal specification techniques for software systems. Students learn to write formal specifications using the Z notation or Alloy, and use model checking tools (SPIN, NuSMV) to verify that software designs satisfy desired properties. The relationship between formal specifications and unit tests is explored, and students practice writing specifications before implementing software.

Advanced Software Architecture: Students study advanced architectural styles and patterns: reactive architectures (event sourcing, CQRS — Command Query Responsibility Segregation), service-oriented architecture (SOA) and microservices at scale, serverless architectures, and domain-driven design (DDD). Architecture evaluation methods — ATAM (Architecture Tradeoff Analysis Method) and CBAM (Cost-Benefit Analysis Method) — are studied and applied.

Software Measurement and Quality: Students learn to measure software quality using metrics such as cyclomatic complexity, coupling, cohesion, lines of code, code churn, defect density, and test coverage. Static analysis tools and techniques — abstract interpretation, data flow analysis, and model checking — are applied to detect software defects automatically. Technical debt quantification and management strategies are covered.

Refactoring and Evolution: Large software systems inevitably require evolution and refactoring. Students study Martin Fowler's catalog of refactoring patterns (Extract Method, Move Method, Replace Conditional with Polymorphism, etc.) and learn to apply them safely using automated refactoring tools. The strangler fig pattern and other legacy modernization strategies are covered for evolving large existing codebases.

Concurrent and Distributed System Design: Advanced concurrency patterns — producer-consumer, readers-writers, active objects, and the reactor pattern — are studied in the context of designing concurrent software. Distributed system design covers consistency models (strong, eventual, causal), consensus algorithms (Paxos, Raft), distributed transactions, and the design of fault-tolerant distributed systems.

Security Engineering: Students learn to integrate security into the software design process: threat modeling (STRIDE, attack trees), secure design principles (least privilege, defense in depth, fail-safe defaults), and the OWASP Top 10 vulnerabilities and their mitigations. Security reviews and penetration testing concepts are introduced.

Weekly Syllabus:
Week 1: Review of software engineering fundamentals; introduction to formal methods.
Week 2: Formal specification — Z notation or Alloy; writing and verifying specifications.
Week 3: Model checking — SPIN or NuSMV; temporal logic (LTL, CTL) and property verification.
Week 4: Advanced architecture patterns — CQRS, event sourcing, and reactive architectures.
Week 5: Microservices at scale — service decomposition, API gateway, and service mesh.
Week 6: Domain-driven design (DDD) — bounded contexts, aggregates, and ubiquitous language.
Week 7: Architecture evaluation — ATAM walkthrough and architectural decision records (ADRs).
Week 8: Midterm exam.
Week 9: Software metrics — cyclomatic complexity, coupling, cohesion, and code churn.
Week 10: Static analysis — data flow analysis, abstract interpretation, and defect detection tools.
Week 11: Refactoring — Fowler's catalog, safe refactoring with tests, and automated refactoring tools.
Week 12: Legacy system modernization — strangler fig pattern and incremental migration strategies.
Week 13: Concurrent system design — concurrency patterns, thread-safe data structures, and deadlock avoidance.
Week 14: Distributed system design — consistency, consensus (Raft), and fault tolerance.
Week 15: Security engineering — threat modeling, secure design principles, and OWASP Top 10.
Week 16: Final exam and software architecture project presentations.

Grading: Design projects (40%), Homework and analysis exercises (20%), Midterm exam (20%), Final exam (20%). The major design project involves analyzing an existing open-source software system, documenting its architecture, identifying quality issues, proposing and implementing improvements, and presenting findings to the class."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/475",
    "label": "CSE 475 - Foundations of Machine Learning",
    "type": "Course",
    "content": """CSE 475: Foundations of Machine Learning introduces students to the mathematical principles and practical algorithms underlying modern machine learning systems. This course takes a rigorous, theory-grounded approach to machine learning, ensuring students understand not just how to apply ML algorithms using libraries, but why the algorithms work, when they can be expected to generalize, and what their fundamental limitations are. Students who complete this course are prepared for advanced ML research and for industry positions involving applied machine learning.

Prerequisites: MAT 343 (Applied Linear Algebra) or MAT 342 with C or better, STP 421 (Probability) or equivalent, and CSE 310 with C or better. The mathematical maturity required for this course is substantial. Students who have not recently worked with linear algebra, calculus, and probability should review these topics before the course begins. Python programming proficiency is also required, as all labs and projects use Python with NumPy, pandas, matplotlib, and scikit-learn.

Supervised Learning: The course begins with the supervised learning framework: training data, features, labels, models, loss functions, and generalization. Linear regression is studied as the foundational supervised learning algorithm, with solutions derived analytically (normal equations) and iteratively (gradient descent). Logistic regression for binary and multiclass classification is covered, including the derivation of the cross-entropy loss and the softmax function. The bias-variance tradeoff is analyzed formally and illustrated through examples. Regularization techniques — L2 (ridge regression) and L1 (LASSO) regularization — are derived and interpreted geometrically and probabilistically (as MAP estimation with Gaussian and Laplace priors, respectively).

Support Vector Machines (SVMs): The hard-margin SVM is formulated as a quadratic programming problem, and its dual form is derived using Lagrangian optimization. The kernel trick is introduced to extend SVMs to non-linear classification using kernel functions (polynomial, RBF, sigmoid). Soft-margin SVMs and the role of the C hyperparameter are studied. SVMs for regression (SVR) are also covered.

Decision Trees and Ensemble Methods: Decision tree construction using information gain (ID3) and Gini impurity (CART) is covered, along with pruning strategies (pre-pruning and post-pruning). Ensemble methods — bagging, random forests, boosting (AdaBoost, Gradient Boosting, XGBoost) — are studied in detail with analysis of why they reduce variance (bagging) or bias (boosting).

Neural Networks and Deep Learning: Feedforward neural networks are introduced: neurons, activation functions (sigmoid, tanh, ReLU, GELU), the universal approximation theorem, backpropagation derivation, and stochastic gradient descent (SGD) with momentum, Adam, and RMSProp optimizers. Regularization for neural networks (dropout, batch normalization, weight decay) is studied. Convolutional Neural Networks (CNNs) and Recurrent Neural Networks (RNNs) are introduced as architectures for structured data.

Unsupervised Learning: K-means clustering, hierarchical clustering (agglomerative and divisive), density-based clustering (DBSCAN), and Gaussian Mixture Models (GMMs) with the EM algorithm are covered. Dimensionality reduction techniques — Principal Component Analysis (PCA), t-SNE, and autoencoders — are studied both theoretically and practically.

PAC Learning and Statistical Learning Theory: The theoretical foundations of machine learning — Probably Approximately Correct (PAC) learning, Vapnik-Chervonenkis (VC) dimension, sample complexity, and the fundamental theorem of statistical learning — provide students with a formal understanding of when and why machine learning works.

Weekly Syllabus:
Week 1: Introduction to ML — supervised, unsupervised, reinforcement learning; the learning framework.
Week 2: Linear regression — normal equations, gradient descent, and polynomial regression.
Week 3: Logistic regression — binary and multiclass; cross-entropy loss and softmax.
Week 4: Bias-variance tradeoff; regularization — ridge regression and LASSO.
Week 5: Support vector machines — hard margin, dual form, and kernel trick.
Week 6: Decision trees — ID3, CART, information gain, and Gini impurity.
Week 7: Ensemble methods — bagging, random forests, AdaBoost, and gradient boosting.
Week 8: Midterm exam.
Week 9: Neural networks — architecture, activation functions, and forward propagation.
Week 10: Backpropagation — derivation, chain rule, and vanishing/exploding gradients.
Week 11: Deep learning — optimizers (SGD, Adam), regularization (dropout, batch norm), and CNNs.
Week 12: Unsupervised learning — K-means, GMMs, and the EM algorithm.
Week 13: Dimensionality reduction — PCA, t-SNE, and autoencoders.
Week 14: Statistical learning theory — PAC learning, VC dimension, and sample complexity.
Week 15: Advanced topics — reinforcement learning overview, transfer learning, and fairness in ML.
Week 16: Final exam and ML project presentations.

Grading: Programming assignments using Python/NumPy/scikit-learn (35%), Mathematical homework (25%), Midterm exam (20%), Final exam (20%). Students complete a semester project involving applying multiple ML methods to a real-world dataset, with written analysis of results."""
  },
  {
    "url": "https://catalog.asu.edu/course/cse/494",
    "label": "CSE 494 - Introduction to Machine Learning (Graduate Level)",
    "type": "Course",
    "content": """CSE 494: Introduction to Machine Learning is the graduate-level entry point into machine learning for MS and PhD students in the Ira A. Fulton Schools of Engineering at Arizona State University. While covering many of the same algorithms as CSE 475, CSE 494 proceeds at a faster pace, with greater emphasis on mathematical rigor, derivations from first principles, research reading, and connections to current state-of-the-art methods. Senior undergraduates with strong mathematical backgrounds may enroll with instructor permission.

Prerequisites: Graduate standing in CSE or a related engineering/science program, or instructor permission. Students are expected to have: strong proficiency in linear algebra (matrix decompositions, eigenvalues, positive semi-definiteness), probability theory (Bayes' theorem, conditional probability, common distributions, expectation, variance), multivariate calculus (partial derivatives, chain rule, Jacobians, Hessians), and programming in Python with NumPy/SciPy/PyTorch.

Mathematical Foundations: The first two weeks are devoted to reviewing and extending the mathematical tools used throughout the course: vector spaces and inner products, matrix calculus (the matrix cookbook, Jacobians, Hessians, and gradients of matrix expressions), convex analysis (convex sets, convex functions, and convex optimization), and information theory (entropy, KL divergence, mutual information).

Probabilistic Machine Learning: A significant portion of the course adopts a Bayesian perspective on machine learning. Bayesian linear regression is derived from the Bayesian perspective, leading to predictive distributions with uncertainty estimates. Gaussian Processes (GPs) are introduced as a powerful non-parametric Bayesian method for regression and classification. Variational inference and the Evidence Lower Bound (ELBO) are derived as tools for approximate Bayesian inference in intractable models.

Advanced Supervised Learning: Kernel methods are studied in depth: Mercer's theorem, the representer theorem, kernel ridge regression, and Gaussian process regression as a kernel method. Structured prediction — sequence labeling with linear-chain CRFs, structured SVMs, and sequence-to-sequence models — is covered for natural language processing applications.

Deep Learning Theory and Practice: Deep learning is covered with more theoretical depth than in CSE 475: the role of depth, expressivity results for deep networks, optimization landscapes (saddle points, flat minima), the implicit regularization of SGD, and connections between neural networks and kernel methods (neural tangent kernel). Transformer architectures, attention mechanisms, and large language models are studied as architectures for sequence data.

Generative Models: Variational Autoencoders (VAEs) are derived from the ELBO objective, and Generative Adversarial Networks (GANs) are studied from the game-theoretic perspective. Diffusion models are introduced as the current state of the art in image generation.

Weekly Syllabus:
Week 1: Mathematical foundations — linear algebra review, matrix calculus, and convex analysis.
Week 2: Information theory — entropy, KL divergence, and the information-theoretic view of learning.
Week 3: Probabilistic models — MLE, MAP, and Bayesian inference; conjugate priors.
Week 4: Bayesian linear regression — predictive distributions and model selection.
Week 5: Gaussian Processes — kernels, GP regression, and GP classification.
Week 6: Kernel methods — Mercer's theorem, representer theorem, and kernel SVM.
Week 7: Variational inference — ELBO derivation, mean-field VI, and amortized inference.
Week 8: Midterm exam.
Week 9: Deep learning theory — expressivity, optimization, and implicit regularization of SGD.
Week 10: Attention and Transformers — self-attention mechanism, positional encoding, and BERT/GPT architectures.
Week 11: Generative models — VAEs and the ELBO; the reparameterization trick.
Week 12: GANs — game-theoretic formulation, Wasserstein GAN, and training instability.
Week 13: Diffusion models — denoising diffusion probabilistic models (DDPMs) and score matching.
Week 14: Reinforcement learning — MDPs, Bellman equations, Q-learning, and policy gradient.
Week 15: Current research — student paper presentations on recent ML conference papers.
Week 16: Final exam and research project presentations.

Grading: Mathematical homework (25%), Programming projects in PyTorch (30%), Research paper critiques (10%), Final research project and report (20%), Final exam (15%). The course involves reading and discussing 15-20 research papers from ICML, NeurIPS, ICLR, and related venues."""
  }
]

# ─────────────────────────────────────────────────────────────
# POLICIES (10 items)
# ─────────────────────────────────────────────────────────────

policies = [
  {
    "url": "https://students.asu.edu/academic-integrity",
    "label": "Academic Integrity Policy",
    "type": "Policy",
    "content": """ACADEMIC INTEGRITY POLICY — ARIZONA STATE UNIVERSITY, FULTON SCHOOLS OF ENGINEERING, COMPUTER SCIENCE PROGRAM

Purpose:
Arizona State University holds academic integrity as one of its core institutional values. The purpose of the Academic Integrity Policy is to ensure that all students, faculty, and staff participate in the educational process in a manner that is honest, ethical, and fair. Integrity in academic work is not merely a rule imposed from above; it is the foundation of the university's educational mission. Degrees awarded by ASU must represent genuine mastery of the subject matter, and the university is responsible to students, employers, graduate schools, and society at large to ensure that this is the case. In the context of the Computer Science program, where the primary currency of assessment is code, mathematical proof, and written analysis, maintaining academic integrity is especially critical. The misrepresentation of another's intellectual work as one's own — whether that work comes from a classmate, an online forum, a code repository, or an artificial intelligence tool — undermines the student's own education, harms classmates who do their own work, and devalues the degree for all graduates.

Rules:
1. Plagiarism: Plagiarism is defined as the representation of another's work as one's own, including copying code, text, mathematical derivations, or diagrams from any source — including but not limited to other students, websites, textbooks, open-source repositories, online forums (e.g., Stack Overflow), and AI-based code generation tools (e.g., GitHub Copilot, ChatGPT, Claude, or similar systems) — without explicit instructor permission and proper attribution. Even paraphrasing or restructuring another's code logic or written argument without attribution can constitute plagiarism.

2. Unauthorized Collaboration: Students may not collaborate on individual assignments unless explicitly permitted by the instructor. Working together to discuss concepts, design approaches, or debugging strategies is encouraged; however, the actual implementation, written answers, or mathematical solutions must be the individual student's own work. Sharing code — either by giving or receiving — is a violation of this policy, even if the intent is to help a struggling classmate.

3. Cheating on Examinations: Bringing unauthorized materials to exams, using electronic devices in violation of exam rules, communicating with other students during exams, or obtaining exam questions or answers in advance are all violations of this policy.

4. Facilitating Academic Dishonesty: Providing assistance that allows another student to violate this policy is itself a violation. This includes sharing one's completed assignments with others, posting assignment solutions online, and providing answers to classmates during exams.

5. Use of Artificial Intelligence: Effective Fall 2023, the use of AI-based code generation and text generation tools on individually graded assignments is prohibited unless the instructor explicitly authorizes and specifies the manner of use. Submitting AI-generated code or text as one's own work is treated as plagiarism.

Process:
When an instructor suspects an academic integrity violation, they must follow a structured reporting and review process:
Step 1 — Investigation: The instructor gathers evidence, which may include code similarity reports (generated by tools such as MOSS or Stanford's CS 106A code comparison system), communication logs, submission metadata (timestamps, edit histories from version control systems), and interviews with the student.
Step 2 — Notification: The instructor notifies the student in writing that an allegation of academic dishonesty is being investigated and invites the student to meet with the instructor to discuss the evidence.
Step 3 — Instructor Resolution: For minor, first-time violations, the instructor may resolve the matter directly by assigning a reduced or zero grade for the assignment and issuing a formal warning. The incident must be reported to the Dean of Students regardless of the disposition.
Step 4 — Formal Review: For more serious violations (fabrication, cheating on exams, facilitation of widespread dishonesty) or repeat violations, the matter is referred to the Academic Integrity Officer or the Dean of Students Office for formal review, which may involve a hearing committee.
Step 5 — Appeals: Students have the right to appeal any academic integrity finding. Appeals must be submitted in writing to the Dean of Students within 10 business days of the written notification of the outcome.

Consequences:
Consequences for academic integrity violations in the CS program range in severity based on the nature of the violation, the extent of the dishonesty, and the student's prior history:
Level 1 (Minor, First Offense): A zero on the assignment or exam component in question. A formal warning placed in the student's academic file. Mandatory completion of an ASU academic integrity tutorial.
Level 2 (Serious Violation or Repeat Offense): Failure in the course (grade of E). A notation of 'XE' (failure due to academic dishonesty) on the student's transcript, which is visible to graduate schools and employers. Suspension from the university for one or two semesters.
Level 3 (Egregious or Systemic Violation): Permanent expulsion from Arizona State University. Revocation of any degrees awarded if the violation is discovered after graduation. Notification to professional licensing bodies if applicable.

It is the responsibility of every student to understand this policy before beginning any assignment. Ignorance of the policy is not accepted as a defense. Students who are uncertain whether a particular action is permitted should consult their instructor before taking that action."""
  },
  {
    "url": "https://students.asu.edu/academic-probation",
    "label": "Academic Probation and Suspension Policy",
    "type": "Policy",
    "content": """ACADEMIC PROBATION AND SUSPENSION POLICY — ARIZONA STATE UNIVERSITY COMPUTER SCIENCE PROGRAM

Purpose:
The Academic Probation and Suspension Policy exists to protect students from academic failure by providing an early warning system and a structured support framework. The purpose of probation is not punitive; rather, it is an intervention designed to alert students that their academic performance has fallen to a level that places their degree progress and continued enrollment at risk, and to connect them with the advising resources, tutoring, and support services they need to return to good academic standing. The university has an obligation both to the student and to the integrity of its degree programs to maintain minimum standards of academic performance. Students who fall below these standards are given a defined period and specific conditions under which to improve their performance, with clear consequences if improvement does not occur.

Rules:
Academic Standing Categories: ASU recognizes four academic standing statuses for undergraduate students:
1. Good Standing: A cumulative GPA at or above 2.0 (on a 4.0 scale) with no pending academic concerns.
2. Academic Warning: A semester GPA below 2.0 but a cumulative GPA still at or above 2.0. This is an advisory status that does not appear on the official transcript but triggers mandatory advising contact.
3. Academic Probation: A cumulative GPA below 2.0. Probation status appears on the student's academic record and may be disclosed on transcript requests depending on context. Students on probation face enrollment restrictions.
4. Academic Suspension: Imposed when a student on academic probation fails to meet the conditions of their probation during the probation period. Suspended students may not enroll in ASU courses for a minimum of one semester.

Conditions of Probation: Students on academic probation are subject to the following conditions:
- They must meet with their assigned academic advisor within the first two weeks of the probationary semester.
- They are limited to a maximum of 14 credit hours per semester during the probation period.
- They must earn a semester GPA of at least 2.0 in each semester during probation (this condition is in addition to the cumulative GPA requirement).
- They must complete an Academic Recovery Plan (ARP) jointly developed with their advisor, identifying specific courses to retake, tutoring resources to use, and study strategies to implement.
- They may be required to participate in mandated tutoring sessions or academic coaching appointments.

Process:
Notification: Students who have fallen below a cumulative 2.0 GPA at the end of a semester are notified by email within two weeks of grade posting. The notification is sent to the student's official ASU email address (@asu.edu). It is the student's responsibility to monitor their ASU email and to respond to notifications promptly.

Probation Review: At the end of each probationary semester, the academic record is reviewed automatically by the Registrar's system. A student's probation status is resolved as follows:
- Lifted (Return to Good Standing): If the student's cumulative GPA has risen to or above 2.0 at the end of the probationary semester.
- Continued (Extended Probation): In some cases, and at the discretion of the advising team, a student whose cumulative GPA has not yet recovered to 2.0 but who demonstrated sufficient progress (semester GPA ≥ 2.0) may be granted an additional probationary semester.
- Suspension: If the student's cumulative GPA remains below 2.0 at the end of the probationary semester, or if the student failed to meet the conditions of probation (e.g., did not meet with an advisor, did not complete the ARP), the student is placed on academic suspension.

Reinstatement: A suspended student who wishes to return to ASU after the mandatory separation period must apply for academic reinstatement through the Dean's office. The reinstatement application requires:
- A written personal statement explaining the factors that led to the academic difficulties and describing concrete steps the student has taken or plans to take to address those factors.
- Evidence of productive activity during the separation period (employment, coursework at another institution, community service, etc.).
- A letter of support from the student's academic advisor or another faculty member.
- An Academic Recovery Plan for the first reinstated semester.

Consequences:
Students on academic probation face real and significant consequences for continued enrollment and financial aid:
- Financial Aid: Federal financial aid (Pell grants, subsidized loans) is subject to Satisfactory Academic Progress (SAP) requirements. Students who fail SAP — which includes maintaining a cumulative 2.0 GPA — risk suspension of federal financial aid, which can be devastating to students who depend on aid to fund their education.
- Scholarship Loss: Many merit-based scholarships (ASU Merit Award, Provost Scholarship, and external scholarships) require a minimum GPA of 3.0 or higher. Students who fall below the scholarship GPA threshold lose the scholarship immediately, with no grace period.
- Course Enrollment Restrictions: Probationary students are blocked from registering for more than 14 credit hours per semester and may be blocked from certain competitive or restricted-enrollment courses until their standing improves.
- Degree Progress: Probationary status can delay graduation if the student is required to retake failed courses, and the credit hour cap may make it difficult to stay on track with the intended graduation timeline.
- Graduate School Applications: Most graduate programs require a minimum 3.0 GPA for admission. A semester with very low grades or a period of academic probation can significantly harm a student's graduate school application, even if the cumulative GPA is eventually brought above the probation threshold.

Students who are approaching academic difficulty are strongly encouraged to reach out to their advisor, a tutoring center, or the ASU Counseling Services before the situation becomes critical. Early intervention is far more effective than late remediation."""
  },
  {
    "url": "https://students.asu.edu/grade-replacement",
    "label": "Grade Replacement Opportunity (GRO) Policy",
    "type": "Policy",
    "content": """GRADE REPLACEMENT OPPORTUNITY (GRO) POLICY — ARIZONA STATE UNIVERSITY

Purpose:
The Grade Replacement Opportunity (GRO) policy is designed to provide undergraduate students with a mechanism to improve their academic record by retaking a course in which they earned a poor grade. Recognizing that students may encounter significant personal, health-related, or circumstantial challenges during their academic career that result in grades that are not representative of their true abilities, the GRO policy gives eligible students a second opportunity to demonstrate mastery of course material. The replaced grade is excluded from the GPA calculation, allowing students to rebuild their academic standing and improve their prospects for graduate school admission, merit aid, and professional licensure. The GRO program reflects ASU's commitment to student success and its recognition that students' circumstances at the time of initial enrollment in a course may not reflect their actual capabilities or potential.

Rules:
Eligibility Criteria: To use the Grade Replacement Opportunity, a student must meet all of the following conditions:
1. The student must be a current, enrolled undergraduate student at Arizona State University.
2. The original course must have been taken at ASU for a letter grade (not pass/fail, not transfer credit).
3. The grade being replaced must be a D, D+, D-, or E (failing grade). Grades of C- and above are not eligible for replacement.
4. The student must retake the same course at ASU — the exact same course number and prefix. A different but similar course cannot be used to replace the grade.
5. The student must have been enrolled at ASU (not solely at ASU Online) when the original course was taken, unless the student is currently enrolled in ASU Online.
6. The GRO request must be filed at the time of retaking the course — it cannot be filed retroactively after the semester in which the course is retaken has ended.

Limitations:
- Total GRO uses: Students are limited to a maximum of three (3) GRO uses in their undergraduate career at ASU.
- Per-course limit: The GRO can be applied only once per course. A student cannot use GRO twice for the same course.
- Degree applicability: Both the original grade and the replacement grade appear on the official transcript, but only the new grade is counted in the GPA. However, professional schools (medical, law, dental) and some graduate programs recalculate GPA including replaced grades, so students should consult with their advisors about the implications for their intended post-graduation plans.
- Honors designations: If the student received a grade of D or E in a course and uses GRO to replace it, the course may still count against their Honors thesis or distinction requirements; consult with the Barrett Honors College advisor if applicable.
- Financial Aid Impact: Repeating a course using GRO counts toward the student's total attempted credit hours, which affects the completion rate requirement for Satisfactory Academic Progress (SAP). Students who are already near the credit hour limit for SAP should consult with the Financial Aid office before using GRO.

Process:
Step 1 — Registration: The student registers for the course they wish to retake through the standard course registration process (MyASU) during the registration period.
Step 2 — GRO Application: The student submits the GRO application form through MyASU or the Registrar's portal. The application must be submitted by the GRO application deadline, which is typically the last day to withdraw from a course with a W (usually around week 9 of the semester). Applications submitted after the deadline will not be processed.
Step 3 — Advisor Consultation: Although advisor consultation is not always mandatory for GRO filing, the Office of the Registrar strongly encourages all students to meet with their academic advisor before submitting a GRO application to discuss the implications for their GPA, financial aid, graduation timeline, and post-graduation plans.
Step 4 — Grade Processing: After the semester ends and final grades are posted, the Registrar's office processes the GRO. The original grade remains visible on the transcript with a notation indicating that it has been replaced, but it is excluded from the GPA calculation. The new grade becomes the grade of record for GPA calculation purposes.
Step 5 — Notification: The student receives an email confirmation from the Registrar's office once the GRO has been processed and the GPA has been recalculated.

Consequences and Considerations:
Impact on GPA: The GRO can have a significant positive impact on a student's cumulative GPA, particularly if the replaced grade was an E (0.0 grade points) and the replacement grade is a C or higher. A student who replaces an E in a 3-credit-hour course with an A effectively gains 12 GPA points, which can raise a 2.3 cumulative GPA by as much as 0.2-0.3 points depending on total credit hours attempted.

Transcript Notation: The official ASU transcript will show both the original grade (with a notation that it has been replaced) and the new grade. The notation reads "Grade Replaced — Excluded from GPA." This means that the original poor grade is not hidden; it is visible to anyone who requests the official transcript. Some professional programs specifically review transcripts for GRO notations as part of their evaluation process.

Non-Replacement Scenarios: If a student retakes a course without filing the GRO, both grades are included in the GPA calculation (average of both). For courses required for the major, the department may count only the most recent grade for progression purposes regardless of GRO status.

Advisor Recommendation: Academic advisors strongly recommend that students use GRO strategically — ideally for core major requirements or courses with a heavy impact on the cumulative GPA — rather than using all three opportunities in the first two years of study, when there is still ample time to recover a GPA through strong performance in subsequent courses."""
  },
  {
    "url": "https://students.asu.edu/withdrawal-policy",
    "label": "Course Withdrawal and Medical Withdrawal Policy",
    "type": "Policy",
    "content": """COURSE WITHDRAWAL AND MEDICAL/COMPASSIONATE WITHDRAWAL POLICY — ARIZONA STATE UNIVERSITY

Purpose:
The Course Withdrawal and Medical/Compassionate Withdrawal Policy provides a formal mechanism through which students experiencing significant personal hardship — including serious medical illness, mental health crises, family emergencies, and other extenuating circumstances beyond the student's control — can withdraw from individual courses or from all courses in a semester without the academic penalty of failing grades. The policy is grounded in ASU's recognition that student life does not pause for illness, bereavement, or crisis, and that a single difficult semester should not permanently derail a student's academic career. By providing a pathway for withdrawal with partial or full grade protection, the university seeks to balance compassion for the student's situation with the need to maintain the integrity of its academic records. The withdrawal policy also serves students' financial interests by establishing clear timelines for tuition refund eligibility.

Rules:
Standard Course Withdrawal (W Grade):
- Students may withdraw from individual courses (receive a 'W' grade) through the end of the ninth week of a regular 15-week semester (or the proportional point in a shorter session).
- A 'W' grade does not affect the GPA calculation; it simply indicates that the student was enrolled and chose to withdraw.
- Withdrawal from a course for which a student has already received a failing grade for academic integrity (an 'XE' grade) is not permitted.
- Withdrawing from a course after the deadline (beyond week 9) requires dean's approval and documentation of extenuating circumstances.
- Students should be aware that receiving multiple W grades can raise concerns about academic progress during graduate school applications and may affect financial aid SAP compliance.

Complete Withdrawal (All Courses):
- Students who wish to withdraw from all courses in a semester must complete a complete withdrawal form through the Registrar's office.
- Students who withdraw completely before the 100% refund deadline receive full tuition refund.
- Students who withdraw completely between the 100% and 50% refund deadlines receive partial refund.
- Students who withdraw completely after the 50% refund deadline receive no tuition refund.
- All W grades and complete withdrawals are recorded on the official transcript.

Medical/Compassionate Withdrawal:
- A Medical or Compassionate Withdrawal is a retroactive withdrawal from all courses in a given semester, used when a student experienced a debilitating medical condition, severe mental health crisis, death of an immediate family member, or other significant emergency that prevented them from performing academically and that they were unable to address at the time through standard withdrawal procedures.
- Medical/Compassionate Withdrawals result in 'W' grades for all courses in the affected semester, retroactively removing any failing grades that may have been posted.
- They may also result in a full or partial tuition refund, at the discretion of the Tuition Appeals Committee, if requested within the allowable timeframe.
- A Medical/Compassionate Withdrawal can only be applied to a semester in which the student was currently enrolled or has completed within the past two years.

Process:
Standard Withdrawal:
Step 1: Log into MyASU and navigate to the 'Classes' section.
Step 2: Select 'Drop/Withdraw' for the course in question.
Step 3: Confirm the withdrawal. A 'W' is immediately recorded on the academic record.
Note: Withdrawing from a course with a tuition refund must be done before the refund deadlines displayed in the Academic Calendar.

Medical/Compassionate Withdrawal:
Step 1 — Documentation Gathering: The student gathers documentation supporting the medical or compassionate withdrawal claim. For medical withdrawals, this typically includes a letter from a licensed physician or mental health professional (psychologist, licensed clinical social worker, psychiatrist) on official letterhead, including the dates the condition affected the student's ability to participate in coursework and a professional recommendation that withdrawal is warranted. For compassionate withdrawals (bereavement, family emergency), supporting documentation includes death certificates, hospital records, police reports, or other official documentation as applicable.
Step 2 — Application Submission: The student submits the Medical/Compassionate Withdrawal Application to the Dean of Students Office (or the equivalent office for online/Downtown students). Applications must typically be submitted within one calendar year of the end of the semester in question, though exceptions may be granted for extraordinary circumstances.
Step 3 — Review: The Dean of Students Office reviews the application and documentation. Additional documentation may be requested. The review process typically takes 2-4 weeks.
Step 4 — Notification: The student is notified by email of the decision. If approved, the Registrar's office retroactively changes all grades in the affected semester to 'W' and initiates any approved tuition refund process.
Step 5 — Academic Re-entry: Students who have used a Medical/Compassionate Withdrawal should work with their advisor to develop a plan for academic re-entry in the following semester, including identifying any prerequisite courses they need to retake and addressing any ongoing health needs through ASU Health Services or Counseling Services.

Consequences:
GPA Impact: Approved Medical/Compassionate Withdrawals retroactively convert all grades in the affected semester to 'W', removing any 'E' or other failing grades from the GPA calculation. This can have a substantial positive impact on a student's cumulative GPA.
Financial Aid: Students who receive a Medical/Compassionate Withdrawal and a tuition refund may be required to return a portion of any Title IV financial aid received (federal grants and loans) for that semester, proportional to the point in the semester at which they withdrew. This is governed by the federal Return of Title IV Funds (R2T4) calculation. Students should consult the Financial Aid office before submitting a Medical/Compassionate Withdrawal application to understand the potential financial aid implications.
Academic Records: The semester in question appears on the transcript with 'W' grades for all enrolled courses, with no notation indicating that the withdrawal was medical in nature — the record is identical to a standard complete withdrawal.
Degree Timeline: Students who use a Medical/Compassionate Withdrawal will typically lose one semester of degree progress and may need to adjust their graduation timeline accordingly."""
  },
  {
    "url": "https://students.asu.edu/transfer-credit-policy",
    "label": "Transfer Credit Evaluation Policy",
    "type": "Policy",
    "content": """TRANSFER CREDIT EVALUATION POLICY — ARIZONA STATE UNIVERSITY COMPUTER SCIENCE PROGRAM

Purpose:
The Transfer Credit Evaluation Policy governs the acceptance, evaluation, and application of coursework completed at other institutions — including other Arizona Board of Regents (ABOR) institutions (University of Arizona and Northern Arizona University), Arizona community colleges, other U.S. four-year universities, and international institutions — toward a degree in Computer Science at Arizona State University. The purpose of this policy is to ensure that transfer students receive fair, consistent, and timely evaluation of their prior academic work; to maximize the extent to which completed coursework is credited toward the ASU degree; and to ensure that transferred courses provide students with the knowledge and skills equivalent to the ASU courses they are intended to replace. The policy is designed to balance the value of recognizing prior learning with the university's responsibility to ensure that all CS graduates have mastered the comprehensive body of knowledge required by the degree program.

Rules:
General Transfer Credit Rules:
1. Credit from accredited U.S. institutions is generally accepted at face value for overall credit hours, provided the coursework is college-level (not developmental/remedial). Credit does not transfer for remedial or pre-college coursework (e.g., MAT 110 or equivalent).
2. The evaluation of transfer credit for equivalency to specific ASU required courses is conducted by the relevant academic department (for CS courses, by the Department of Computer Science and Engineering within the Fulton Schools). Administrative staff handle the initial posting of transfer credits, but equivalency determinations for major requirements are made by faculty or designated academic advisors.
3. Transfer credit from Arizona community colleges is governed by the Arizona Statewide Articulation Policy. Courses that appear on the Statewide Articulation Agreement (AGEC — Arizona General Education Curriculum) automatically transfer with equivalency for the corresponding ASU general education requirements.
4. International transfer credit is evaluated on a course-by-course basis. Official transcripts and, in some cases, course syllabi, must be submitted for evaluation. The international transcript evaluation may be performed by a third-party credential evaluation service (such as WES or ECE) if the institution is not well-known in the U.S. context.
5. Credit by Examination (AP, IB, CLEP): College Board Advanced Placement (AP) credit is accepted with a score of 3 or higher for most subjects, and a score of 4 or higher for credit in science and mathematics subjects. International Baccalaureate (IB) Higher Level courses are accepted with a score of 4 or higher. CLEP exams are accepted for general education credit but typically not for upper-division major requirements.

Computer Science Specific Rules:
- Core CS courses (CSE 110, 205, 230, 240, 310, 330, etc.) are only granted equivalency if the transferred course covers the same or substantially equivalent content, as determined by the department. Equivalency is typically determined through review of the course syllabus, textbook, and sometimes a placement interview with a faculty member.
- Courses transferred as general elective credit (posted as CSE 4XX or CSE 3XX with no specific equivalency) count toward the total credit hours required for graduation but do not fulfill specific major requirements.
- A maximum of 64 credit hours of community college coursework can be applied toward the ASU bachelor's degree. This is an ABOR policy and cannot be waived.
- Students who transfer with a complete Arizona AGEC (30 credit hours of lower-division general education) have their Lower Division General Studies requirements automatically fulfilled.
- Upper-division coursework (courses numbered 300 and above) taken at community colleges is generally accepted as elective credit but may not fulfill upper-division major requirements, as community colleges typically do not offer upper-division coursework.

Process:
Step 1 — Initial Transcript Submission: Upon admission or during the application process, students submit official transcripts from all previously attended institutions directly to the ASU Registrar's Office. Unofficial transcripts may be used for advising purposes but cannot be used for official credit posting.
Step 2 — Automated Equivalency Posting: The Registrar's office uses the Transfer Credit Equivalency Database to automatically post credits for known course equivalencies. For Arizona community college courses and many common courses from U.S. universities, equivalencies are pre-established in the database and post automatically within 2-4 weeks of transcript receipt.
Step 3 — Manual Review Request: For courses not found in the database, or for courses for which the student believes the automatic equivalency is incorrect, the student submits a Transfer Credit Equivalency Review Request through MyASU, attaching the course syllabus, textbook information, and any other relevant documentation.
Step 4 — Departmental Review: The Computer Science and Engineering department assigns a faculty reviewer or designated advisor to evaluate the submitted materials. The reviewer compares the course content against the ASU course the student is requesting equivalency for. The review process typically takes 4-6 weeks from the date of submission.
Step 5 — Notification and Appeal: The student is notified by email of the decision. If the equivalency is denied, the student has the right to appeal by submitting additional documentation or requesting a meeting with the department's Undergraduate Academic Advisor. Appeals must be submitted within 30 days of the notification.

Consequences:
- If a transferred course is granted equivalency to a required major course, the student does not need to retake that course and receives degree credit.
- If equivalency is denied and the student believes the denial was incorrect, they should pursue the appeal process promptly, as degree planning depends on knowing which requirements remain.
- Students who begin degree planning at ASU without completing the transfer credit evaluation process risk enrolling in courses they may not need, which can delay graduation and increase tuition costs.
- Transfer credits do not replace ASU grades in the GPA calculation — only grades earned at ASU contribute to the ASU GPA. However, transfer credits count toward total credit hours for financial aid purposes and graduation requirements."""
  },
  {
    "url": "https://students.asu.edu/satisfactory-academic-progress",
    "label": "Satisfactory Academic Progress (SAP) and Financial Aid Policy",
    "type": "Policy",
    "content": """SATISFACTORY ACADEMIC PROGRESS (SAP) AND FINANCIAL AID POLICY — ARIZONA STATE UNIVERSITY

Purpose:
The Satisfactory Academic Progress (SAP) Policy governs the requirements that students must meet to maintain eligibility for federal, state, and institutional financial aid programs at Arizona State University. Federal law (specifically, the Higher Education Act of 1965, as amended) requires all institutions that administer Title IV federal financial aid to establish and enforce SAP standards. The purpose of SAP is to ensure that students who receive financial aid are making meaningful progress toward completion of their degree, and to prevent the expenditure of public funds on students who are not advancing academically. The SAP policy applies to all recipients of federal grants (Pell, TEACH), federal loans (Direct Subsidized, Direct Unsubsidized, PLUS), federal work-study, state grants (AZ Leveraging Educational Assistance Partnership — LEAP), and most institutional scholarships. Students who fail to meet SAP standards lose eligibility for financial aid until they either meet the standards or successfully appeal for a SAP waiver.

Rules:
SAP has three components, all of which must be satisfied simultaneously:

Component 1 — Minimum GPA (Qualitative Standard):
- Undergraduate students must maintain a minimum cumulative GPA of 2.0 on a 4.0 scale.
- Graduate students must maintain a minimum cumulative GPA of 3.0 on a 4.0 scale.
- The GPA is evaluated at the end of each payment period (semester) in which the student received financial aid.

Component 2 — Completion Rate (Pace/Quantitative Standard):
- Students must successfully complete at least 67% of all credit hours attempted at ASU.
- 'Attempted' credit hours include all enrolled credit hours, whether or not aid was received, including withdrawn courses (W grades), failed courses, incomplete grades (I), and repeated courses.
- 'Successfully completed' credit hours are those for which a grade of D- or better was earned (or a Passing grade in a Pass/Fail course).
- Example: A student who has attempted 60 credit hours must have successfully completed at least 40.2 (60 × 0.67), rounded up to 41 credit hours.

Component 3 — Maximum Timeframe (Duration Standard):
- Students may receive financial aid for a maximum of 150% of the published program length.
- For a standard 120-credit-hour bachelor's degree, the maximum number of attempted credit hours for which aid is eligible is 180 (120 × 1.5).
- Transfer credits count toward the maximum timeframe even if they did not transfer with equivalency to specific ASU courses.
- Students who reach the 150% maximum timeframe are ineligible for all federal, state, and most institutional aid.

Process:
SAP Evaluation: SAP is evaluated automatically by the Financial Aid Office at the end of each semester after final grades are posted. No action is required by the student for the evaluation to occur.

SAP Warning: A student who fails to meet one or more SAP standards at the end of a semester is placed on SAP Warning for the following semester. During the Warning semester, the student remains eligible for financial aid but is notified that they must meet all SAP standards by the end of the Warning semester to maintain aid eligibility.

SAP Suspension: A student who fails to meet SAP standards at the end of the Warning semester is placed on SAP Suspension and is immediately ineligible for all financial aid covered by this policy.

SAP Appeal (Reinstatement of Aid): A student on SAP Suspension who has experienced extenuating circumstances (documented illness, death of an immediate family member, divorce, natural disaster, severe mental health crisis, or other circumstances beyond the student's control) may appeal for reinstatement of financial aid by submitting a SAP Appeal Form, including:
- A personal statement explaining the circumstances that caused the SAP failure.
- Documentation supporting the stated circumstances (medical records, death certificate, police report, etc.).
- A current Academic Recovery Plan (ARP) developed in conjunction with the student's academic advisor that outlines a realistic path to meeting SAP standards.

The SAP Appeal is reviewed by the Financial Aid SAP Committee, which typically meets weekly. Students are notified of the outcome by email within 2-4 weeks of appeal submission. If the appeal is approved, the student is placed on Financial Aid Probation and must meet the conditions of the ARP.

Financial Aid Probation: During a Financial Aid Probation semester, the student receives aid for one semester. At the end of that semester, their progress is evaluated against the ARP milestones. If the student meets the milestones, probation continues. If not, aid is suspended again and the student must appeal again.

Consequences:
Loss of Aid: Students on SAP Suspension immediately lose eligibility for all Title IV aid, including Pell Grants, federal loans, federal work-study, and most state and institutional aid. This can result in an inability to pay tuition for the following semester.
Enrollment Impact: Some students on SAP Suspension who cannot pay tuition without aid may be unable to enroll in the following semester, further delaying graduation.
Retroactive Loss: In cases of fraud or misrepresentation in a SAP appeal, aid received during the fraudulent period may need to be repaid in full.
Academic Consequences: SAP Suspension typically coincides with or follows academic probation, compounding the student's difficulties. Students are encouraged to address academic challenges before they affect financial aid eligibility."""
  },
  {
    "url": "https://students.asu.edu/incomplete-grade-policy",
    "label": "Incomplete Grade (I Grade) Policy",
    "type": "Policy",
    "content": """INCOMPLETE GRADE (I GRADE) POLICY — ARIZONA STATE UNIVERSITY

Purpose:
The Incomplete Grade (I Grade) Policy provides a mechanism for students who have been performing satisfactorily in a course but who are unable to complete all required coursework by the end of the semester due to circumstances beyond their control. The 'I' grade is intended as a temporary grade, allowing the student time to complete the missing work after the semester ends without having to retake the entire course. It is emphatically not a mechanism for students who are failing a course to defer or avoid a poor grade; the 'I' grade is only appropriate when the student has completed a substantial portion of the course with satisfactory work and is missing only a specific, defined piece of remaining work. The policy protects students from being penalized for genuine hardship while maintaining the academic integrity of the grading system.

Rules:
Eligibility for an Incomplete Grade:
1. The student must have completed a substantial portion of the course (typically 60% or more of graded work) with passing-level performance.
2. The remaining incomplete work must be a specific, identifiable component — such as a final exam, a final project, a lab report, or a research paper — not a general pattern of missed assignments throughout the semester.
3. The reason for non-completion must be circumstances beyond the student's control that arose late in the semester, such as a medical emergency, serious illness, death of an immediate family member, military deployment, or other documented crisis.
4. The student must request the 'I' grade before the last day of regularly scheduled classes (not the finals period). Instructors cannot assign an 'I' grade without the student's request.
5. Both the student and the instructor must agree to an Incomplete Grade Contract specifying exactly what work remains, the deadline for completing the work, and the grade that will be assigned if the work is not completed by the deadline.

Grade Conversion Timelines:
- The standard deadline for completing an 'I' grade is one year from the end of the semester in which the 'I' was awarded.
- Some departments have stricter timelines (e.g., one semester). The department-specific timeline is specified in the Incomplete Grade Contract.
- If the student does not complete the required work by the deadline, the 'I' automatically converts to the default grade specified in the Incomplete Grade Contract (typically an 'E' or a grade calculated based on a zero for the missing work).
- Extensions to the Incomplete Grade deadline require written agreement from the instructor and must be approved by the department chair or designee before the original deadline expires.

Process:
Step 1 — Student Request: The student contacts the instructor before the last day of regularly scheduled classes and requests an 'I' grade, explaining the circumstances and providing any documentation the instructor requests.
Step 2 — Incomplete Grade Contract: The instructor and student jointly complete the Incomplete Grade Contract, specifying: (a) the exact work remaining, (b) the deadline for completion (no more than one year from semester end), (c) the default grade if the work is not completed, and (d) how the final grade will be calculated upon completion of the missing work.
Step 3 — Grade Submission: The instructor submits 'I' as the final grade for the student at grade submission time, along with the Incomplete Grade Contract to the department's academic coordinator for record-keeping.
Step 4 — Completion of Work: The student completes the missing work independently (not by re-enrolling in the course) and submits it to the instructor by the agreed deadline. The work must be submitted directly to the instructor, not through the current semester's course management system.
Step 5 — Grade Change: Upon receiving and evaluating the completed work, the instructor submits a Grade Change Request through the Faculty portal, converting the 'I' to the earned final letter grade. This must be done within 30 days of receiving the student's work.

Consequences:
GPA Impact: An 'I' grade has no immediate impact on the student's GPA — it is excluded from GPA calculations until it converts to a letter grade. Once converted, the final letter grade is factored into the GPA retroactively.
Financial Aid Impact: An 'I' grade affects the completion rate component of SAP. Credit hours in which an 'I' is received are counted as attempted but not successfully completed until the 'I' converts to a passing grade. This can jeopardize a student's SAP compliance. Students receiving financial aid who have 'I' grades should consult with the Financial Aid office to understand the impact on their aid eligibility.
Auto-Conversion: If the 'I' grade automatically converts to an 'E' (failing grade) due to non-completion, the student will need to retake the course. The 'E' and the replacement grade from retaking the course will both appear on the transcript unless the student uses the Grade Replacement Opportunity (GRO), subject to GRO eligibility.
Degree Progress: An 'I' grade in a prerequisite course may prevent the student from enrolling in the next course in the sequence in the following semester, since most systems require a letter grade (not an 'I') to verify prerequisite completion. Students with 'I' grades in prerequisite courses should notify their advisor and petition for an enrollment override if necessary."""
  },
  {
    "url": "https://students.asu.edu/dean-approval-policy",
    "label": "Dean's Approval and Exception Request Policy",
    "type": "Policy",
    "content": """DEAN'S APPROVAL AND EXCEPTION REQUEST POLICY — FULTON SCHOOLS OF ENGINEERING, ASU

Purpose:
The Dean's Approval and Exception Request Policy establishes the formal process through which students may request exceptions to standard academic policies, procedures, and requirements that are not otherwise modifiable through standard channels such as advisor approval or prerequisite waivers. The Dean's Approval process is the mechanism of last resort for students who face extraordinary circumstances that justify deviation from standard rules, and it ensures that all exception requests are reviewed consistently, fairly, and with appropriate institutional oversight. The Dean of the Fulton Schools of Engineering (or their designated representative, the Associate Dean for Academic Affairs or the Assistant Dean for Student Services) has the authority to approve or deny exception requests in areas including but not limited to: late course withdrawals, overload enrollment (more than 18 credit hours in a semester), retroactive grade appeals, exceptions to residency requirements, and waivers of certain major requirements.

Rules:
Types of Requests Requiring Dean's Approval:
1. Late Course Withdrawal (after Week 9): A student requesting a course withdrawal after the standard withdrawal deadline must obtain Dean's approval. The request must be supported by documentation of extenuating circumstances (medical, family emergency, military).
2. Credit Hour Overload: Students wishing to enroll in more than 18 credit hours in a semester must obtain Dean's approval. The student must demonstrate a GPA of 3.5 or higher and provide a compelling academic reason for the overload.
3. Retroactive Grade Appeals: Disputes about a grade that could not be resolved through the standard Grade Appeal Process within the department are escalated to the Dean's level.
4. Waiver of Major Requirements: In rare cases, a student may petition for a waiver of a specific required course if they can demonstrate equivalent learning through documented professional experience, prior coursework, or other means.
5. Reinstatement After Suspension: Students seeking reinstatement to the Fulton Schools after academic suspension must obtain Dean's approval as part of the formal reinstatement process.
6. Late Adds After Census Date: Adding a course after the census date (typically the end of the second week of classes) requires both instructor and Dean's approval.

Eligibility and Standards for Approval:
Exception requests are not routinely approved. The Dean's office applies a high standard for approval, requiring that: (a) the circumstances justifying the exception were extraordinary and beyond the student's control; (b) the student acted in good faith and sought help through standard channels before escalating to the Dean's level; and (c) approving the exception is consistent with the educational mission of the program and would not compromise academic standards.

Process:
Step 1 — Advisor Consultation: The student meets with their academic advisor to discuss the situation and confirm that a Dean's exception is the appropriate remedy. The advisor may resolve some issues without Dean's involvement through standard administrative actions.
Step 2 — Documentation Preparation: The student prepares the required documentation for the specific exception type. This typically includes: a personal statement explaining the circumstances and why the exception is warranted; supporting documentation (medical records, military orders, death certificate, etc.); and any relevant academic records (grade reports, enrollment history).
Step 3 — Application Submission: The student submits the Dean's Exception Application form, along with all documentation, to the Fulton Student Services office. Applications can be submitted in person, by email, or through the MyASU student portal depending on the request type.
Step 4 — Initial Review: The Student Services coordinator performs an initial review to ensure the application is complete. Incomplete applications are returned to the student for additional information.
Step 5 — Dean's Review: The completed application is reviewed by the Associate Dean for Academic Affairs or the designated exception review committee. The review typically takes 5-10 business days for standard requests and up to 20 business days for complex cases involving retroactive grade changes or suspension reinstatement.
Step 6 — Notification: The student is notified of the decision by email. Approved exceptions include a written statement of the conditions of the exception (e.g., a late withdrawal approval includes the 'W' grade posting date and any required follow-up actions). Denied exceptions include a written explanation of the reason for denial.
Step 7 — Appeals: If the Dean's level exception is denied, the student may appeal to the ASU Provost's office within 30 days. The Provost's office review is final and binding.

Consequences:
Approved: The approved exception takes effect as described in the approval notice. Students must complete any conditions attached to the approval (e.g., completing a course, meeting a GPA threshold) or the exception may be rescinded.
Denied: A denial does not change the student's academic situation from what it was before the request. The student may need to pursue alternative paths (retaking a course, using GRO, revising their degree plan) in consultation with their advisor.
Abuse of the Process: Submitting false or misleading information in support of a Dean's exception request is a violation of the Academic Integrity Policy and may result in disciplinary action independent of and in addition to the denial of the exception request."""
  },
  {
    "url": "https://students.asu.edu/academic-appeals",
    "label": "Grade Appeal and Academic Appeals Policy",
    "type": "Policy",
    "content": """GRADE APPEAL AND ACADEMIC APPEALS POLICY — ARIZONA STATE UNIVERSITY

Purpose:
The Grade Appeal and Academic Appeals Policy provides students with a formal, structured process for challenging grades, academic decisions, and other actions taken by faculty or academic administrators that the student believes to be arbitrary, capricious, or in violation of published academic policies. This policy is grounded in the principle that students have a right to fair and consistent evaluation of their academic work and that faculty and instructors must apply published grading criteria in a fair and transparent manner. The appeals process is not intended to allow students to challenge an instructor's academic judgment about the quality of the student's work (i.e., you cannot appeal simply because you believe you deserved a higher grade); rather, it is designed to address procedural errors, violations of published grading policies, or discriminatory or arbitrary grading that has no academic basis.

Rules:
Grounds for a Grade Appeal: A grade appeal may be submitted on the following grounds only:
1. Procedural Error: The instructor made an error in calculating or recording the grade that resulted in an incorrect final grade being posted.
2. Arbitrary or Capricious Grading: The final grade was assigned in an arbitrary manner inconsistent with the grading criteria published in the course syllabus, or the instructor applied different grading standards to different students without academic justification.
3. Policy Violation: The grade was assigned in a manner that violates a published ASU policy (e.g., the instructor did not follow the published late work policy, or the instructor graded work that was submitted before the deadline as if it were late).
4. Discrimination: The grade was influenced by the student's race, color, national origin, sex, disability, age, religion, sexual orientation, or other protected characteristics in violation of federal or state anti-discrimination laws or ASU's non-discrimination policy.

Non-Grounds for a Grade Appeal:
- Disagreement with the instructor's subjective evaluation of the quality of the student's work (essay writing, code quality, presentation effectiveness) is not grounds for a grade appeal.
- Disappointment that the grade is lower than expected or lower than what the student believes they deserved based on effort alone is not grounds for a grade appeal.
- Situations where the student failed to follow course procedures (e.g., submitting to the wrong portal, missing a deadline due to forgetting) are generally not grounds for appeal unless the procedures were unclear or unevenly enforced.

Timelines: Grade appeals must be initiated within 30 calendar days of the posting of the final grade for the course. Late appeals are not accepted except in extraordinary documented circumstances.

Process:
Level 1 — Informal Resolution with Instructor: The student contacts the instructor (in person during office hours or by email) to discuss the grade and identify whether it was assigned correctly. The student should come to this meeting prepared with the course syllabus, all graded work, and a specific, clear explanation of why they believe an error was made. Most grade discrepancies are resolved at this level.

Level 2 — Department-Level Appeal: If the issue is not resolved with the instructor, the student submits a formal Grade Appeal Form to the department chair (or designee) within 30 days of the final grade posting. The form must include: (a) a clear statement of the specific grounds for the appeal (from the approved grounds above); (b) all supporting documentation; (c) evidence that the student attempted to resolve the issue directly with the instructor; and (d) the specific remedy sought (e.g., correction of a calculation error, review of a specific assignment).

The department chair reviews the appeal and may consult with the instructor, review the graded work, and interview the student if necessary. The chair issues a written decision within 15 business days.

Level 3 — College-Level Appeal: If the student believes the department-level decision was itself arbitrary or procedurally flawed, they may escalate to a college-level appeal committee within 15 business days of the department's decision. The college-level committee reviews the record of the department-level process and the decision, and may hear from both the student and the instructor. The committee's decision is typically final at the college level.

Level 4 — Provost-Level Appeal: In the most serious cases involving alleged discrimination or significant procedural violations at the college level, the student may appeal to the Office of the Provost. The Provost's decision is final and binding.

Consequences:
If Appeal is Successful: The grade is corrected as warranted. Depending on the magnitude of the grade change, the correction may affect GPA, academic standing, financial aid eligibility, and degree progress.
If Appeal is Unsuccessful: The original grade stands. The student may explore other options such as retaking the course (potentially using GRO) or, in extreme cases where discrimination is alleged, filing a complaint with the U.S. Department of Education's Office for Civil Rights.
Retaliation: Any form of retaliation against a student for filing a grade appeal is prohibited under ASU policy and may subject the faculty member to separate disciplinary action."""
  },
  {
    "url": "https://students.asu.edu/graduate-admission-requirements",
    "label": "CS Graduate Program Admission Requirements and Policies",
    "type": "Policy",
    "content": """COMPUTER SCIENCE GRADUATE PROGRAM ADMISSION REQUIREMENTS AND POLICIES — ARIZONA STATE UNIVERSITY

Purpose:
This policy document describes the admission requirements, application procedures, and conditional admission policies for the Master of Science (MS) and Doctor of Philosophy (PhD) programs in Computer Science at Arizona State University's Ira A. Fulton Schools of Engineering. The graduate admission process is designed to identify candidates who demonstrate the academic preparation, intellectual capacity, and potential to succeed in and contribute to graduate-level scholarship and research in computer science. The purpose of establishing clear admission requirements is to ensure that admitted students have the foundational knowledge necessary to thrive in graduate coursework without undue remediation, and to maintain the quality and reputation of ASU's graduate programs in computer science.

Rules:
MS in Computer Science — Admission Requirements:
1. Bachelor's Degree: Applicants must hold a bachelor's degree from an accredited institution, in any field, though applicants with undergraduate degrees in computer science, software engineering, computer engineering, mathematics, electrical engineering, or closely related fields are preferred.
2. GPA: A minimum undergraduate GPA of 3.0 on a 4.0 scale is required. Applicants with a GPA between 2.75 and 3.0 may be considered for conditional admission at the discretion of the admissions committee.
3. Prerequisites: Applicants must have completed coursework equivalent to the following ASU undergraduate courses or demonstrate comparable knowledge: (a) Data Structures and Algorithms (CSE 310 equivalent), (b) Operating Systems (CSE 330 equivalent), (c) Computer Architecture (CSE 230/420 equivalent), (d) Discrete Mathematics (MAT 243 equivalent), and (e) Linear Algebra (MAT 343 equivalent). Applicants who are missing one or two prerequisites may be admitted with the condition that they complete the missing courses within their first year of graduate study (typically as non-credit background requirements).
4. GRE: The GRE General Test is optional for domestic applicants but recommended for international applicants whose undergraduate institutions are not well-known in the U.S. context. Some research-focused tracks (particularly the PhD) may require GRE scores. The GRE Subject Test in Computer Science, while not required, is helpful for applicants whose undergraduate degree is not in CS.
5. Statement of Purpose: A personal statement (typically 500-1000 words) describing the applicant's academic background, research interests, professional goals, and reasons for choosing ASU's CS graduate program. Applications that identify specific ASU faculty whose research aligns with the applicant's interests are viewed more favorably.
6. Letters of Recommendation: Three letters of recommendation are required. At least two should be from faculty members who can speak to the applicant's academic and research potential. Professional letters (from employers) may substitute for one academic letter for applicants who have been in the workforce for more than two years.
7. TOEFL/IELTS: International applicants whose native language is not English must demonstrate English proficiency through TOEFL (minimum score 80 iBT) or IELTS (minimum score 6.5). Some programs require higher scores (90 iBT / 7.0 IELTS) for teaching assistantship eligibility.

PhD in Computer Science — Additional Requirements:
In addition to the MS requirements, PhD applicants are expected to:
1. Demonstrate a clear research direction and identify potential faculty advisors willing to supervise the dissertation.
2. Provide evidence of prior research experience through publications, presentations, or research project descriptions.
3. Have a strong academic record with a GPA of 3.5 or higher strongly preferred.
4. Submit a research statement (separate from the statement of purpose) describing prior research experience and the proposed research direction in detail.

Conditional Admission:
Students who do not fully meet all admission requirements but who show strong potential may be admitted conditionally. Conditional admission imposes specific requirements the student must meet within a defined timeframe to transition to full, unconditional admission. Common conditions include:
- Completing one or more prerequisite courses with a grade of B or higher before beginning graduate coursework.
- Maintaining a minimum GPA of 3.0 in the first 9 credit hours of graduate coursework.
- Completing the English language preparation program (for international students with borderline English proficiency scores).

Process:
Application Deadlines: For Fall semester admission, the priority deadline is December 1 (for funding consideration) and the final deadline is January 15. For Spring semester admission, the final deadline is September 1. Applications submitted after the final deadline are reviewed on a space-available basis and are unlikely to be considered for teaching assistantship or research assistantship funding.

Application Submission: All application materials (online application form, transcripts, statement of purpose, recommendation letters, GRE/TOEFL scores) must be submitted through the ASU Graduate Admissions portal (gradapp.asu.edu). Paper submissions are not accepted.

Review Process: Applications are reviewed by the Graduate Admissions Committee of the CS department. The committee evaluates applications holistically, considering GPA, coursework rigor, research experience, statement of purpose quality, and recommendation letter content. Particularly for PhD applicants, the availability of a willing faculty advisor is a critical factor in the admission decision.

Decision Notification: Applicants are notified of admission decisions by email. Decisions are typically released in February for Fall applicants (for applications submitted by the December priority deadline) and on a rolling basis for other deadlines.

Consequences of Non-Compliance with Conditional Admission Requirements:
Students who are admitted conditionally and who fail to meet the conditions of their admission (e.g., failing to achieve a B in required prerequisite courses, failing to achieve the minimum GPA in initial graduate coursework) are subject to dismissal from the graduate program. Dismissed students receive a letter explaining the grounds for dismissal and a description of their appeal rights. Dismissed students who wish to appeal must do so within 30 days of receiving the dismissal notice by submitting a written appeal to the Graduate Director of the CS department."""
  }
]

# ─────────────────────────────────────────────────────────────
# FAQ / EXCEPTION SCENARIOS (10 items)
# ─────────────────────────────────────────────────────────────

faqs = [
  {
    "url": "https://students.asu.edu/faq/transfer-credit-cs-equivalency",
    "label": "FAQ: How do I get a community college CS course to count for CSE 205?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I took an Object-Oriented Programming course at my local community college before transferring to ASU. How do I get it to count for CSE 205 (Object-Oriented Programming and Data Structures)?

Overview:
This is one of the most common questions received by the CS undergraduate advising office at ASU. The short answer is: it depends on the specific course content, and you will need to submit a transfer credit equivalency review request to the CS department. The process is detailed below, but be prepared for the possibility that your community college OOP course may transfer as a generic elective rather than as a direct substitute for CSE 205, particularly if the community college course did not include a substantial data structures component.

Detailed Explanation:
CSE 205 at ASU is a dual-topic course that covers two major subject areas: (1) Object-Oriented Programming in Java, including inheritance, polymorphism, interfaces, abstract classes, generics, and the Java Collections Framework; and (2) Data Structures, including linked lists, stacks, queues, binary trees, binary search trees, heaps, and hash tables, with formal time complexity analysis using Big-O notation. Most community college OOP courses cover the first topic (OOP in Java or Python) reasonably well, but many do not cover data structures at the same depth as CSE 205. This is the most common reason that community college OOP courses do not receive direct equivalency to CSE 205 — they may be granted equivalency to CSE 110 instead, or posted as generic lower-division CS credit.

What You Should Do:
Step 1 — Check the Transfer Credit Equivalency Database: Before doing anything else, log into MyASU, go to the Registrar's transfer credit portal, and search for your community college and your specific course. If an equivalency has already been established, it will be posted automatically and you do not need to take further action.

Step 2 — Gather Your Course Syllabus: If there is no automatic equivalency, you need to request a manual review. The most important document for this process is the detailed course syllabus from the community college course, including: a week-by-week schedule of topics, the textbook (author, title, edition), a list of all graded assignments and projects, and the grading breakdown. The more detailed the syllabus, the better your chances of a favorable review.

Step 3 — Submit a Transfer Credit Equivalency Review Request: In MyASU, navigate to 'My Academics' → 'Transfer Credit' → 'Request Equivalency Review.' Attach your course syllabus and any other supporting materials (sample assignments, project descriptions if available). In the 'Requested Equivalency' field, enter 'CSE 205' as the desired equivalency.

Step 4 — Wait for Departmental Review: The request is routed to the CS&E department's transfer credit faculty reviewer. This review typically takes 4-6 weeks during peak periods (August-September and January-February). You can check the status of your request in MyASU.

Step 5 — Respond to Requests for Additional Information: The reviewer may request additional documentation — for example, a description of the data structures covered in your course, or copies of assignments that demonstrate the level of algorithmic thinking required. Respond promptly and thoroughly to these requests.

Possible Outcomes:
Outcome A — Full Equivalency: Your course is granted direct equivalency to CSE 205. You do not need to take CSE 205 and may proceed directly to courses that have CSE 205 as a prerequisite (such as CSE 310 or CSE 330). This is the best-case scenario and typically occurs when your community college course explicitly and thoroughly covered both OOP and data structures including linked lists, trees, heaps, and Big-O analysis.

Outcome B — Partial Credit / CSE 110 Equivalency: Your course is granted equivalency to CSE 110 (the introductory course) instead of CSE 205. This typically occurs when the course covered OOP in Python rather than Java, or when the data structures component was minimal or absent. In this case, you will still need to take CSE 205 at ASU.

Outcome C — Generic Elective Credit: Your course transfers as generic lower-division CS elective credit (posted as CSE 1XX or CSE 2XX with no specific equivalency). The credit counts toward your total credit hours for financial aid and graduation purposes but does not fulfill any specific major requirement.

If your outcome is B or C and you believe it should be A, you may appeal the decision by requesting a meeting with the department's undergraduate advisor and providing additional evidence of the course's content.

Important Note: Even if your community college OOP course transfers as CSE 205 equivalent, you should honestly assess whether your knowledge is at the CSE 205 level before proceeding to CSE 310. Students who received CSE 205 equivalency for a less rigorous course sometimes struggle in CSE 310 because they lack depth in data structures. If you have any doubts, consider auditing the relevant data structures topics or completing online resources before starting CSE 310.

Financial Aid and Timeline Considerations: Transfer credits do not affect your ASU GPA, but they do count toward your total attempted credit hours for SAP purposes. If receiving CSE 205 equivalency saves you 3 credit hours, this reduces the total credit hours needed for your degree and may accelerate your graduation timeline, potentially saving one semester of tuition."""
  },
  {
    "url": "https://students.asu.edu/faq/medical-withdrawal-grades",
    "label": "FAQ: Can I withdraw from all my courses due to illness after the semester ends?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I was very sick during the second half of last semester and received failing grades in three courses. My doctor says I had a serious illness. Can I withdraw from those courses retroactively now that the semester is over?

Overview:
Yes — this situation is exactly what the Medical/Compassionate Withdrawal process is designed to address. A retroactive Medical Withdrawal allows students who experienced a serious illness, mental health crisis, or other documented emergency during a semester to withdraw from all courses in that semester after the fact, converting failing or otherwise poor grades to 'W' grades that do not affect the GPA. However, the process has specific requirements and is not guaranteed to be approved. Below is a comprehensive explanation of the process and what to expect.

Your Situation and How It Fits the Policy:
To qualify for a Medical Withdrawal, you must demonstrate that:
1. You experienced a serious medical condition (physical or mental health) that significantly impaired your ability to perform academically.
2. The condition was beyond your control — you did not make a deliberate choice to stop attending class, but rather were incapacitated or otherwise unable to perform.
3. The condition has been diagnosed and documented by a licensed medical or mental health professional.
4. You are applying within the allowable timeframe (typically within one year of the end of the affected semester, though this can sometimes be extended).

Based on your description — a serious illness that your doctor can document — you appear to meet the basic criteria. However, approval is not automatic. The Dean of Students Office reviews each case individually and considers the totality of the evidence.

Step-by-Step Process:
Step 1 — Obtain Medical Documentation: Your most important document is a letter from your treating physician (or psychiatrist/psychologist/LCSW for mental health conditions) written on official clinical letterhead. The letter should include:
- Your name and date(s) of treatment or the duration of the illness.
- A professional opinion that the illness significantly impaired your ability to participate in academic coursework during the specific semester in question.
- A statement that the conditions warrant academic accommodation in the form of medical withdrawal.
- The physician's contact information, signature, and license number.

Note: A clinical diagnosis alone is not always sufficient — the physician must explicitly connect the diagnosis to your inability to perform academically during the relevant period. Physicians sometimes need guidance on what information to include; it is appropriate to share the Medical Withdrawal application requirements with your doctor.

Step 2 — Gather Supporting Evidence: In addition to the medical letter, gather any other documentation that supports your claim:
- Records of medical appointments, emergency room visits, or hospitalizations during the semester.
- If you were hospitalized or had surgery, hospital discharge records provide strong, objective evidence.
- Emails to your instructors from the time of the illness, if any, mentioning your health situation.
- Evidence of academic decline corresponding to the period of illness (e.g., grades showing a sharp drop after a certain point in the semester).

Step 3 — Download and Complete the Medical Withdrawal Application: The application form is available on the Dean of Students website (dos.asu.edu). Complete all sections carefully. The personal statement section is your opportunity to explain, in your own words, what happened, how it affected your ability to complete coursework, and why you were unable to withdraw from courses at the time (i.e., why you are applying retroactively rather than having withdrawn during the semester).

Step 4 — Submit the Application: Submit the completed application and all supporting documentation to the Dean of Students Office. For on-campus students, this can be done in person or by email. For ASU Online students, submission is by email or through the online portal.

Step 5 — Wait for Review and Respond to Follow-Up Requests: The review process typically takes 2-4 weeks. The Dean of Students Office may contact you with follow-up questions or requests for additional documentation. Respond promptly and thoroughly.

Step 6 — Receive Decision: You will be notified by email of the decision. If approved, the Registrar will retroactively change all grades in the affected semester to 'W'. If a tuition refund is also requested, that is handled through a separate Tuition Appeals process.

What Happens If Approved:
- All grades in the affected semester (the semester you are withdrawing from) are changed to 'W'.
- Your cumulative GPA is recalculated excluding those courses, potentially significantly improving your standing.
- If you were on academic probation due to those grades, the improved GPA may resolve your probation status.
- Financial Aid: As noted in the Medical Withdrawal Policy, you may be required to return a portion of financial aid received for the withdrawn semester (R2T4 calculation). Consult the Financial Aid office to understand the specific financial impact before finalizing the application.

What Happens If Denied:
- The original grades remain on your transcript.
- You may appeal the denial by submitting additional documentation within 15 business days.
- If you believe the denial was improper, you may escalate to the Dean's office.
- You still have other options: Grade Replacement Opportunity (GRO) for up to 3 courses with D or E grades, retaking the courses with a fresh start, or a Dean's exception for a late withdrawal from individual courses.

Special Consideration — Ongoing Condition: If your illness is an ongoing condition (a chronic illness, a mental health condition that requires ongoing management) rather than a one-time event, you should also register with the Student Accessibility and Inclusive Learning Services (SAILS) office. SAILS can provide academic accommodations (extended time on exams, alternative testing environments, flexibility on attendance policies) that can prevent future academic crises of this type."""
  },
  {
    "url": "https://students.asu.edu/faq/prerequisite-waiver",
    "label": "FAQ: How do I get a prerequisite waiver to take CSE 310 without CSE 205?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I have extensive professional programming experience and have self-taught data structures. Can I get a prerequisite waiver to skip CSE 205 and enroll directly in CSE 310?

Overview:
Prerequisite waivers in the Computer Science program at ASU are possible but not commonly granted, and the bar for approval is relatively high. The prerequisite system exists to protect students from enrolling in courses for which they lack the foundational knowledge, and faculty take this responsibility seriously. That said, the university recognizes that some students — particularly those with prior professional experience, self-taught backgrounds, or strong transfer course histories — may genuinely possess the knowledge equivalent to a prerequisite course without having formally taken it. A structured process exists for these students to demonstrate their knowledge and request a prerequisite waiver.

Understanding What CSE 205 Knowledge CSE 310 Requires:
Before pursuing a prerequisite waiver, you need to honestly assess whether your knowledge of data structures and OOP is at the CSE 205 level. CSE 310 builds directly on CSE 205 in several specific ways:
- Algorithm analysis: CSE 310 assumes fluency with Big-O, Big-Theta, and Big-Omega notation, recurrence relations, and the Master Theorem. If you cannot comfortably analyze the time complexity of recursive and iterative algorithms, you are not ready for CSE 310.
- Data structures: CSE 310 uses and extends linked lists, stacks, queues, binary trees, and BSTs without re-teaching them. If you have only surface-level familiarity with these structures and have never implemented them from scratch in a strongly-typed language like Java, you will struggle.
- Java proficiency: CSE 310 programming assignments are typically in Java. You need to be comfortable with Java generics, interfaces, and the Java Collections Framework.

If you genuinely have all of these skills at a high level, a prerequisite waiver may be appropriate. If you are uncertain, the recommendation is to take CSE 205 — it will either confirm your knowledge (allowing you to progress quickly and confidently) or reveal gaps that would have caused you to fail CSE 310.

Process for Requesting a Prerequisite Waiver:
Step 1 — Review the Course Syllabus: Download the CSE 205 syllabus from the ASU course catalog or the CS department website. Review every topic listed. Be honest with yourself about which topics you know thoroughly and which you know only superficially.

Step 2 — Compile Your Evidence: The prerequisite waiver request must be supported by evidence of your equivalent knowledge. Acceptable forms of evidence include:
- Transcripts from another institution showing a course clearly equivalent to CSE 205 (in which case, a transfer credit equivalency review rather than a prerequisite waiver is the appropriate process — see the Transfer Credit FAQ).
- A professional portfolio demonstrating implementation of all major data structures (linked list, BST, heap, hash table) in a production codebase, with documentation of the data structures' role in the software system.
- Open-source contributions showing data structures implementation (GitHub repository with substantial commit history).
- Completion of a recognized data structures course on a platform such as Coursera, edX, or MIT OpenCourseWare, with a certificate of completion and documentation of the course content.

Step 3 — Email the CS Undergraduate Advisor: Send an email to the CS undergraduate advising office (csugadvising@asu.edu or the current contact available on the department website) requesting a prerequisite waiver for CSE 205. Include: (a) your ASU ID, (b) a brief explanation of your background and why you believe you have equivalent knowledge, and (c) the evidence you have compiled in Step 2.

Step 4 — Placement Interview or Challenge Exam: In many cases, the department requires the student to demonstrate their knowledge through one of the following:
- A placement interview with a CS faculty member, during which you are asked to solve data structures problems on a whiteboard or demonstrate your knowledge of time complexity analysis.
- A challenge exam (not offered every semester — availability varies). The challenge exam covers all topics in CSE 205; students who pass with a score of 80% or higher are granted credit for CSE 205 and may proceed to CSE 310.

Step 5 — Administrative Enrollment Override: If the prerequisite waiver is approved, the faculty advisor provides an enrollment override code or submits a permission form to the Registrar, allowing you to enroll in CSE 310 despite the unmet prerequisite in the system.

Important Caveats:
- A prerequisite waiver is not the same as course credit. If you receive a waiver for CSE 205, the 3 credit hours of CSE 205 are not added to your degree credit total. You still need to accumulate the full credit hours required for the CS degree through other means.
- If you receive a waiver and then struggle in CSE 310, the waiver will not protect you from failing the course. Academic consequences are the student's responsibility.
- The most streamlined path, if you truly believe you have CSE 205-level knowledge, is to attempt the challenge exam or complete a formal online course with a verifiable certificate. These provide stronger evidence than a self-assessment alone."""
  },
  {
    "url": "https://students.asu.edu/faq/gro-for-cs-core",
    "label": "FAQ: Can I use GRO to replace a D in CSE 310?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I received a D+ in CSE 310 (Data Structures and Algorithms) last semester. I want to apply the Grade Replacement Opportunity (GRO) when I retake it. Am I eligible, and how do the logistics work?

Overview:
Yes, a D+ in CSE 310 makes you eligible for the Grade Replacement Opportunity (GRO), provided you meet all other GRO eligibility requirements (current undergraduate student at ASU, original course taken at ASU for a letter grade, you have not already used your three GRO allocations). This is actually one of the more common uses of the GRO in the CS program, as CSE 310 is a notoriously challenging course and students who struggle with it on the first attempt often benefit greatly from a fresh start.

GRO Eligibility Confirmation for Your Situation:
Let's check the GRO eligibility criteria against your situation:
- Eligible grade: D+ is in the range of eligible grades (D-, D, D+, E). ✓
- Same course: You must retake CSE 310 at ASU — not an equivalent course at another institution. ✓ (assuming you plan to retake CSE 310 at ASU)
- Taken at ASU: The original course was taken at ASU. ✓
- GRO allocation remaining: You have not already used 3 GROs. (Verify this in MyASU → Academics → GRO Information.) Check before proceeding.
- Timing: The GRO must be filed during the semester you retake the course, not after grades are posted. ✓ (assuming you file at the right time)

GPA Impact of the GRO:
A D+ is worth 1.3 grade points per credit hour. CSE 310 is a 3-credit course. So a D+ contributes 3.9 GPA points to your overall GPA. An 'A' in CSE 310 (4.0 grade points × 3 = 12 GPA points) would represent a gain of 8.1 GPA points from this course upon GRO replacement. In practical terms: if you have accumulated 60 credit hours before using the GRO, replacing a D+ with an A would raise your cumulative GPA by approximately 0.135 points (8.1 / 60). If you have 30 credit hours, the impact is approximately 0.27 points. The fewer total credit hours you have, the bigger the GPA impact of any individual course.

Prerequisite and Registration Implications:
Here is an important logistical issue: with a D+ in CSE 310, you technically passed the course (D- or above is a pass in terms of credit), but a D+ does not satisfy the 'C or better' requirement that many upper-division CS courses impose as a prerequisite for CSE 310. Check each upper-division course's prerequisites in the course catalog. Most require CSE 310 with a C or better. This means that with a D+, you cannot register for those courses until you retake CSE 310 and earn a C or higher. The GRO process will ultimately replace the D+ with your new grade, but you need to retake and pass CSE 310 with at least a C before the prerequisite blocks lift.

During the semester in which you are retaking CSE 310, you can request an enrollment override from your academic advisor to take upper-division CS courses simultaneously if you are close to graduating and the timing is critical. This is evaluated on a case-by-case basis.

How to File the GRO:
Step 1: Register for CSE 310 in the upcoming semester through the standard registration process in MyASU.
Step 2: After the add/drop period opens (typically the first day of classes), log into MyASU and navigate to 'My Academics' → 'Grade Replacement Opportunity.'
Step 3: Select CSE 310 as the course for which you are applying the GRO.
Step 4: Submit the application. You will receive a confirmation email.
Step 5: Complete the semester and earn the best grade you can in CSE 310.
Step 6: After final grades are posted, the GRO is processed automatically by the Registrar's office. Your D+ is excluded from the GPA calculation and the new grade takes its place.

Strategies for Success on the Retake:
Since you have already taken CSE 310 once, you have a significant advantage on the retake: you know what the course covers, you know where you struggled, and you can target your preparation specifically to those areas. Before the retake semester, consider:
- Reviewing the textbook chapters where you struggled (most CSE 310 sections use CLRS — 'Introduction to Algorithms' by Cormen, Leiserson, Rivest, and Stein, or a similar algorithms textbook).
- Practicing algorithm problems on platforms like LeetCode, HackerRank, or Codeforces — specifically problems tagged as 'Graph Algorithms,' 'Dynamic Programming,' 'Greedy,' and 'Tree' — as these are the topics most heavily tested in CSE 310.
- Attending SI (Supplemental Instruction) sessions if offered for CSE 310. These free sessions are led by students who previously excelled in the course.
- Forming a study group early in the semester and meeting regularly.
- Going to office hours consistently, particularly when problem sets are assigned, not just when you are stuck.

Financial Aid Note: Retaking CSE 310 with GRO counts as repeating a previously passed course. Federal financial aid regulations limit aid eligibility for repeated courses. Specifically, you can receive aid for retaking a previously passed course only once. Since you passed CSE 310 with a D+ (passing), you can receive aid to retake it one time with a GRO. Consult the Financial Aid office if you are uncertain about this."""
  },
  {
    "url": "https://students.asu.edu/faq/cs-to-grad-school",
    "label": "FAQ: What GPA and preparation do I need to get into a top CS PhD program?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I am a junior in the CS program at ASU with a 3.6 cumulative GPA. I want to apply to top CS PhD programs (MIT, Stanford, CMU, UC Berkeley). What GPA, research experience, and other preparation do I need?

Overview:
This is one of the most important questions an ambitious CS undergraduate can ask, and the answer is more nuanced than a simple GPA cutoff. The short answer is that your 3.6 GPA is in the competitive range for top PhD programs, but GPA alone is rarely the deciding factor for admission to the most elite programs. Research experience, publications or research contributions, letters of recommendation from research mentors, and the strength of your statement of purpose are often more decisive factors, particularly for programs at MIT, Stanford, CMU, and Berkeley. This FAQ provides a comprehensive breakdown of what top programs look for.

GPA Considerations:
A 3.6 GPA is solid and within the admitted student range at most top programs. The average GPA of admitted PhD students at programs like CMU CS, Stanford CS, and MIT EECS typically falls between 3.7 and 3.9, but admitted students with GPAs of 3.5-3.6 are not unusual, particularly when other parts of the application are exceptionally strong. More important than the raw GPA is the quality of courses you have taken:
- Strong performance in upper-division theory courses (CSE 355 — Theory of Computation), algorithms (CSE 310, CSE 450), and systems (CSE 330) is valued more highly than a high GPA earned through easier courses.
- Upward trajectory matters: a student who earned a 3.3 GPA in their first two years and a 3.9 in their last two years tells a compelling story of academic maturation.
- Grades in research-adjacent courses (machine learning, computer vision, computational biology, etc.) are noted by admissions committees in the relevant subfields.

Research Experience:
For top PhD programs, research experience is not optional — it is nearly essential. The PhD is a research degree, and admissions committees want evidence that you have experience doing research and that you find it engaging and are good at it. Ways to get research experience as an ASU undergraduate:
- FURI (Fulton Undergraduate Research Initiative): ASU's flagship undergraduate research program. Apply in the spring of your sophomore or junior year for a summer or following-semester research stipend. Work with a CS faculty member on an ongoing research project. This is the single most impactful thing you can do to prepare for PhD applications.
- Directed Research: Enroll in CSE 485 (Research in Computer Science) or a similar independent study course with a faculty mentor. This provides course credit for research activity and a stronger justification for spending time on research rather than coursework.
- REU (Research Experience for Undergraduates): NSF-funded summer research programs at universities across the country. Apply in December-January for the following summer. REU experience at a highly ranked university (with a faculty mentor whose letter you will request for PhD applications) is extremely valuable.
- Publications and Presentations: Even a workshop paper, a co-authored paper, or a poster presentation at a reputable conference (ASPLOS, SOSP, OSDI, NeurIPS, ICML, CVPR, depending on your research area) is a major differentiator. You do not need to have a top-tier publication to be admitted, but evidence of research output — even a preprint on arXiv — is valued.

Letters of Recommendation:
Letters from research supervisors who can speak to your research potential are the most important letters in a PhD application. A letter from a faculty member who worked with you intensively on research for 6-12+ months and can describe your specific contributions, your intellectual curiosity, your ability to overcome obstacles, and your potential to become an independent researcher is far more valuable than a letter from an instructor who gave you an A in class. Strategy: begin working with potential letter writers at least a year before your application deadline. Do not ask for letters from faculty you have not worked with closely — form letters from professors who can only speak to your coursework performance are much less impactful than letters from research supervisors.

GRE (if required): Most top CS PhD programs made GRE scores optional during COVID-19 and many have kept them optional or eliminated them entirely as of 2024-2025. Check each program's current policy. If you take the GRE, aim for V > 155, Q > 165, and AW > 4.0. A high Quant score is expected from CS applicants; a low Quant score is a red flag.

Statement of Purpose: Your statement of purpose (SOP) is your opportunity to articulate why you want a PhD, what research you have done and what you learned from it, what research you want to do in graduate school, and why the specific program you are applying to is the right fit. Name specific faculty members at the target institution whose research aligns with your interests and explain why their work excites you. Be specific, not generic. Admissions committees read hundreds of SOPs and can immediately identify generic statements.

Timeline for Your Junior Year:
- Spring of Junior Year: Apply to FURI, identify faculty research supervisors for summer research, register for CSE 485 in summer or fall, begin working with a faculty mentor.
- Summer Between Junior and Senior Year: Research, ideally in an REU or on-campus with an ASU faculty member. Begin narrowing PhD program list.
- Fall of Senior Year: Begin drafting SOP (September), request letters of recommendation (October — give letter writers 4-6 weeks minimum), submit applications (December 1 for most programs).

Programs and Realistic Expectations: At 3.6 GPA with strong research experience and good letters, you are a competitive applicant at the 10-30 ranked programs and a possible admit (with strong other factors) at MIT/Stanford/CMU/Berkeley. PhD admissions at the very top programs are extremely competitive — acceptance rates of 3-5% — and involve significant randomness. Apply broadly (12-15 programs spanning reach, target, and safety tiers)."""
  },
  {
    "url": "https://students.asu.edu/faq/appeal-academic-suspension",
    "label": "FAQ: I've been academically suspended. How do I appeal and get reinstated?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I just received a notice that I am academically suspended from the CS program at ASU because my cumulative GPA dropped below 2.0 during my probationary semester. I want to come back. What can I do?

Overview:
Being academically suspended is a serious situation, but it is not the end of your academic career. ASU has a formal reinstatement process that gives suspended students the opportunity to return after a mandatory separation period, provided they can demonstrate that the circumstances that led to their academic difficulties have been addressed and that they have a realistic plan for success upon return. This FAQ walks you through the full process step by step and provides advice on how to make the strongest possible case for reinstatement.

Understanding Why Suspension Happened:
Before beginning the reinstatement process, it is important to honestly reflect on why your GPA dropped below 2.0 and why you were unable to meet the probation conditions. Common causes of academic suspension in the CS program include: choosing too many difficult courses simultaneously (e.g., CSE 310 + CSE 330 + CSE 355 in the same semester), insufficient study time due to work commitments or personal responsibilities, undiagnosed or untreated mental health conditions (depression, anxiety, ADHD), personal or family crises, academic underpreparedness (gaps in math or programming background), and ineffective study habits. Understanding the root cause is essential to crafting a credible reinstatement plan.

Mandatory Separation Period:
Academic suspension at ASU requires a minimum separation period of one full semester (not counting summer sessions). During this period, you may not take coursework at ASU. You can, however:
- Take courses at a community college to demonstrate renewed academic commitment. These credits may transfer back to ASU and can strengthen your reinstatement application.
- Work, volunteer, or engage in other productive activities that demonstrate personal growth and responsibility.
- Seek treatment for any mental health, substance use, or other personal issues that contributed to your academic difficulties.

Preparing Your Reinstatement Application:
The reinstatement application is submitted to the Dean of Students / Associate Dean for Academic Affairs of the Fulton Schools after the mandatory separation period. The application typically requires:

1. Personal Statement (1-2 pages): This is the most important component. It should address:
- Honest acknowledgment of the factors that led to your academic difficulties.
- Specific steps you have taken during the separation period to address those factors (counseling, academic tutoring, community college coursework, improved financial situation, etc.).
- A realistic and specific plan for success upon reinstatement, including which courses you plan to take, what support services you will use, and how your situation has changed since the suspension.
- Why you want to complete your CS degree at ASU and what you will do with it.

2. Documentation of Productive Activity: Transcripts from community college courses taken during the separation period, employment records, letters from supervisors or counselors, or other evidence that you were engaged in productive, growth-oriented activity during the separation.

3. Academic Recovery Plan (ARP): Developed in collaboration with your academic advisor (you should contact your advisor during the separation period to begin developing this plan, even before the separation period ends). The ARP identifies specific courses to retake (those for which you received E grades), a semester-by-semester schedule for completing the remaining degree requirements, GPA targets for each semester, and specific resources you will use (tutoring, SI, mental health counseling, etc.).

4. Letters of Support: Optional but helpful — letters from faculty members, academic advisors, employers, or counselors who can speak to your growth and readiness to return.

Submitting the Application: The reinstatement application is submitted to the Fulton Student Services office. Submission deadlines are typically: July 1 for Fall reinstatement, November 1 for Spring reinstatement. Applications submitted after these deadlines are reviewed on a space-available basis and are much less likely to be approved.

Review Process: The Associate Dean for Academic Affairs reviews the application. In some cases, an interview with the student may be requested. Decisions are typically communicated within 3-4 weeks of the application deadline.

Conditions of Reinstatement: If approved, reinstatement is conditional. Common conditions include:
- First semester back: maximum 12 credit hours.
- Must earn a semester GPA of 2.5 or higher in the first reinstated semester.
- Must use specified support services (advising appointments, tutoring, counseling).
- Must meet with advisor every 4 weeks for the first year.
- Failure to meet any condition may result in permanent dismissal.

If Reinstatement is Denied: If your application is denied, you have the right to appeal the decision in writing within 15 business days. You may also reapply for reinstatement after an additional semester of separation if you can demonstrate additional growth and changed circumstances.

Practical Advice: The single most important factor in a reinstatement decision is the credibility of your plan. A student who can clearly articulate what went wrong, demonstrate concrete change, and present a realistic path forward is far more likely to be approved for reinstatement than a student whose personal statement is vague or defensive. Be specific, take ownership of past failures without making excuses, and show evidence — not just promises — of change."""
  },
  {
    "url": "https://students.asu.edu/faq/internship-credit",
    "label": "FAQ: Can I get academic credit for my CS internship?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I have a software engineering internship at a major tech company this summer. Can I receive academic credit for the internship, and how does the process work?

Overview:
Yes, ASU does offer academic credit for qualifying internship experiences through courses such as CSE 484 (Internship in Computer Science) or SES 484 / CSE 484 combined through the Fulton Schools. Receiving academic credit for an internship formalizes your work experience as part of your academic record and, for some students, allows them to use the experience to fulfill elective credit requirements. However, receiving academic credit for an internship involves some academic obligations beyond simply completing the internship itself — you will typically need to document your learning and submit academic work (a reflective journal, a technical report, a project portfolio, or a capstone presentation) to the supervising faculty member. This FAQ explains the full process.

Does the Internship Qualify?
Not all internships qualify for academic credit. The internship must:
1. Be in a field directly related to your Computer Science degree program (software engineering, data science, cybersecurity, systems engineering, hardware design, and similar roles qualify; retail or customer service roles, even at tech companies, typically do not).
2. Be a paid or formally structured unpaid internship (volunteer positions are evaluated on a case-by-case basis).
3. Involve a minimum number of hours of work, typically 40 hours per credit hour sought (e.g., 120 hours for a 3-credit internship).
4. Be supervised by a professional (not a student) at the host organization who can provide a formal evaluation of your performance.
5. Take place at an approved employer — most legitimate companies in the tech industry qualify, but the faculty supervisor has the authority to determine whether a particular internship meets the educational quality standard.

How Many Credits Can I Receive?
Most students take CSE 484 for 1-3 credit hours. The credit hours must correspond to the number of hours worked, at a rate of approximately 40 hours per credit hour. A standard 10-12 week summer internship at 40 hours/week (400-480 total hours) would support 3 credit hours of internship credit. A part-time internship during the academic semester might support 1-2 credit hours.

Process for Enrolling in CSE 484:
Step 1 — Secure the Internship: You must have a confirmed internship offer before applying for internship credit. The offer letter or confirmation email from the employer is required documentation.

Step 2 — Identify a Faculty Supervisor: You need a CS faculty member to serve as your academic supervisor for the internship course. This does not need to be your research advisor; it can be any CS faculty member who agrees to supervise your internship experience. Email your preferred faculty member a brief description of your internship (company name, role, start/end dates, approximate hours per week) and ask if they are willing to supervise CSE 484 for you.

Step 3 — Complete the Internship Registration Form: Download the CSE 484 registration form from the department website. The form requires: your information, the faculty supervisor's information and signature, the employer supervisor's information and contact details, the internship start and end dates, the total expected hours, the proposed number of credit hours, and a brief description of the learning objectives and what technical skills you expect to develop.

Step 4 — Submit the Form: Submit the completed, signed form to the CS undergraduate coordinator (ugcoord@asu.edu or the current email on the department website). If approved, you will receive an enrollment override to add CSE 484 to your schedule.

Step 5 — Complete the Internship and Academic Requirements: During the internship, you must meet the academic obligations agreed upon with your faculty supervisor. These typically include:
- A weekly or bi-weekly reflective journal or log documenting what you worked on, what you learned, and how it connects to your CS coursework.
- A final technical report (typically 10-15 pages) describing a significant technical project or problem you worked on during the internship, your approach to solving it, and its outcome.
- Optionally, a brief presentation to the faculty supervisor or a small group at the end of the semester.

Step 6 — Employer Evaluation: Your supervisor at the employer organization completes a brief performance evaluation form (provided by the CS department), which is submitted directly to your faculty supervisor at ASU.

Step 7 — Final Grade: The faculty supervisor assigns a final grade based on the quality of your academic work (reflective journal, technical report, presentation) and the employer evaluation. Grades of A-E apply; S/U (Satisfactory/Unsatisfactory) grading is available by request.

How Internship Credits Count Toward the Degree:
CSE 484 credits typically count as free elective credits toward the bachelor's degree, not as specific required major course substitutes. The CS program requires a minimum number of free elective credit hours for graduation, and CSE 484 can fulfill some or all of these requirements. Internship credits do not substitute for required technical courses (CSE 310, CSE 330, etc.) unless a specific exception is granted by the Dean's office based on exceptional circumstance.

Important Note for International Students:
International students on F-1 visas who want to do a paid off-campus internship must obtain Curricular Practical Training (CPT) authorization from the International Students and Scholars (ISS) office before beginning work. CPT is only authorized for internships that are a required or integral part of an established curriculum — taking CSE 484 for credit is one way to satisfy this requirement. Begin the CPT process at least 4-6 weeks before your internship start date, as processing can take several weeks and work cannot begin before CPT is authorized."""
  },
  {
    "url": "https://students.asu.edu/faq/double-major-cs-math",
    "label": "FAQ: How do I pursue a double major in Computer Science and Mathematics?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I am interested in both theoretical computer science and pure mathematics. How do I pursue a double major in Computer Science (BS) and Mathematics (BS) at ASU, and how many additional credits does the Math major add?

Overview:
A double major in Computer Science and Mathematics is one of the most intellectually coherent and career-valuable double majors available at ASU. The two disciplines share significant common ground — discrete mathematics, probability, linear algebra, and theoretical CS have deep mathematical roots — and pursuing both degrees provides exceptional preparation for graduate school in either field, for research careers in academia or industry, and for careers in quantitative finance, cryptography, data science, and algorithm engineering. The administrative process for declaring a double major is straightforward, but the coursework requires careful planning to manage degree requirements across two demanding programs within a reasonable timeframe.

Understanding the Double Major Structure at ASU:
ASU does not offer a "double major" in the traditional sense at some universities; instead, students pursue two bachelor's degrees simultaneously. This means you will graduate with two separate bachelor's degrees — a BS in Computer Science and a BS in Mathematics — rather than a single degree with a double major notation. This is actually advantageous, as both degrees appear on your transcript and diploma with equal standing.

To graduate with both degrees, you must satisfy all requirements for both programs, subject to the following:
- A maximum of 30 credit hours of coursework can be shared ("double-counted") between the two degrees. Courses that fulfill requirements in both programs only need to be taken once, not twice.
- You must complete a minimum of 30 unique credit hours for the second degree (the degree with fewer total requirements or the one completed second).
- The total credit hours required for both degrees simultaneously is typically 150-165 credit hours, compared to 120 credit hours for CS alone.

Course Overlap and Double-Counting:
The substantial overlap between the CS and Mathematics programs significantly reduces the additional credit burden. Key courses that count toward both degrees:
- MAT 243 (Discrete Mathematical Structures): Required for CS, counts toward Math lower-division requirements.
- MAT 271/272 (Calculus): Required for CS as a prerequisite to other math courses, counts toward Math requirements.
- MAT 343 (Applied Linear Algebra): Required for CS (especially for ML/AI tracks), core Math requirement.
- STP 421 (Probability) or MAT 472 (Probability): Required for CS data science tracks, core Math requirement.
- CSE 355 (Theoretical Computer Science): CS requirement, may count as an upper-division Math elective.
- MAT 471 (Real Analysis): Math requirement, provides mathematical foundations useful for advanced ML and algorithms.

With strategic course selection, the overlap means that completing both degrees typically requires approximately 30-45 additional credit hours beyond the CS degree alone, rather than the full 120 credit hours of a separate Math BS.

Mathematics BS Requirements:
The BS in Mathematics at ASU (as of the most recent catalog) requires approximately 120 credit hours total, including:
- Core calculus sequence: MAT 265, MAT 266, MAT 267 (Calculus I, II, III — 12 credit hours)
- Linear Algebra: MAT 343 or MAT 342 (3 credit hours)
- Differential Equations: MAT 275 (3 credit hours)
- Abstract Algebra: MAT 441 (3 credit hours)
- Real Analysis: MAT 371 and MAT 472, or MAT 471 (6 credit hours)
- Probability: STP 421 or MAT 472 (3 credit hours)
- Complex Variables: MAT 416 or MAT 462 (3 credit hours)
- Elective upper-division Math courses (12+ credit hours)
- General education requirements (many shared with the CS degree)

Process for Declaring a Double Major (Dual Degree):
Step 1 — Academic Advising Appointment: Schedule an appointment with both your CS advisor and a Math department advisor. Explain your goal of completing both degrees and ask for a preliminary credit-hour analysis based on your current transcript.

Step 2 — Develop a Multi-Semester Plan: Work with your advisors to create a semester-by-semester plan that maps out all remaining required courses for both degrees. Identify the double-counted courses, the courses unique to CS, and the courses unique to Math. Determine a realistic graduation timeline.

Step 3 — Declare the Second Major: Submit the Change of Degree/Add Major form through MyASU or the Registrar's office. Select 'BS Mathematics' as the additional program. Your major will then appear in MyASU as a dual enrollment. Note: some students add the Math major retroactively (after already being in good standing in CS); this is permitted as long as you meet the Math program's admission requirements (typically a minimum GPA of 2.5 in prior math coursework).

Step 4 — Complete Requirements: Work through both degree plans over the next several semesters. Use academic advising checksheets to track your progress toward both sets of requirements.

Realistic Timeline:
Most students who enter ASU as CS freshmen and want to complete both degrees need 4.5-5 years. Students who enter with AP Calculus credit (shortening the Math calculus sequence) or who take heavy course loads (15-17 credit hours per semester) can potentially complete both in 4 years. Students who transfer from a community college with significant transfer credit in both areas may also be able to complete both degrees in 4 years. Attempting both degrees in 4 years without AP credit or heavy course loads is very difficult and risks academic burnout.

Career Benefits:
The CS + Mathematics double degree combination is highly valued in:
- Quantitative finance (trading algorithms, risk modeling, options pricing — firms like Jane Street, Citadel, Two Sigma, and Renaissance Technologies specifically recruit Math/CS dual majors)
- Cryptography and security (most cryptographic research requires deep mathematical training in number theory and abstract algebra)
- Machine learning research (theoretical ML draws heavily on real analysis, probability, and optimization theory)
- PhD programs in CS Theory (having a Math degree is a significant advantage for PhD programs in computational complexity, algorithms, cryptography)
- Graduate study in Mathematics (having the CS background broadens research opportunities, particularly in areas like computational topology, algebraic combinatorics, and mathematical logic)"""
  },
  {
    "url": "https://students.asu.edu/faq/cse-minor-non-cs-majors",
    "label": "FAQ: I am a Biology major. Can I pursue a CS minor, and which courses should I take?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I am a Biology major interested in bioinformatics and computational biology. I have heard that a CS minor would be valuable for my career. How do I declare a CS minor, and which courses should I prioritize?

Overview:
A Computer Science minor is an excellent complement to a Biology major, particularly given the explosive growth of bioinformatics, computational biology, biomedical data science, and machine learning applications in biology. Biology employers and graduate programs in the life sciences increasingly value computational skills, and a formal CS minor on your transcript signals to these audiences that you have received structured, rigorous training in programming and computer science — not just self-taught Python skills. This FAQ explains the CS minor requirements, the declaration process, and specific course recommendations for Biology majors interested in bioinformatics.

CS Minor Requirements at ASU:
The Computer Science minor at ASU requires a minimum of 18 credit hours of CS coursework, including:
- Required Core: CSE 110 (Principles of Programming, 3 credit hours) and CSE 205 (Object-Oriented Programming and Data Structures, 3 credit hours). Both must be completed with a grade of C or better. These two courses form the mandatory foundation of the minor.
- Upper-Division Electives: At least 12 credit hours of upper-division CS courses (courses numbered 300 or above). A minimum of 9 of these 12 credit hours must be taken at ASU (not transferred from another institution).
- GPA Requirement: A minimum grade of C must be earned in each course counted toward the minor. The overall GPA in minor courses must be 2.0 or higher.
- Double-Counting Restriction: At most 6 credit hours used for the CS minor may also count toward another major or minor requirement (e.g., if your Biology program requires one programming course, only one course — 3 credit hours — can be double-counted toward both the Bio requirement and the CS minor).

Recommended Pathway for Biology / Bioinformatics:
Given your Biology background and bioinformatics interest, the following course sequence is specifically recommended:

Year 1 of Biology Program (with CS Minor):
- CSE 110 (Principles of Programming, Fall): Learn Python basics — this is the language most widely used in bioinformatics. You will use skills from this course immediately in your biology research.
- CSE 205 (Object-Oriented Programming and Data Structures, Spring): Learn more advanced programming constructs and data structures that underpin bioinformatics algorithms (sequence alignment uses dynamic programming; phylogenetic tree algorithms use graph data structures).

Year 2:
- CSE 310 (Data Structures and Algorithms): Highly recommended even though it is not required for the minor. Understanding dynamic programming (used in sequence alignment, RNA structure prediction) and graph algorithms (used in biological network analysis) at a formal level will set you apart from Biology majors who only know superficial programming. If taking CSE 310 feels like too much alongside a full Biology courseload, it can be postponed to Year 3.
- BIO 373 or equivalent bioinformatics-adjacent biology course: Many Biology programs at ASU have computational biology electives — take these alongside your CS courses.

Year 2-3 Upper-Division CS Electives for Bioinformatics:
- CSE 412 (Database Management): Biological databases (NCBI, UniProt, PDB, Ensembl) are relational and non-relational databases. Understanding database management, SQL, and NoSQL databases is directly applicable to bioinformatics data management.
- CSE 475 (Foundations of Machine Learning): Machine learning is transforming biology — protein structure prediction (AlphaFold), drug discovery, genomics, medical imaging. This course provides the theoretical foundation for understanding and applying ML in biological contexts.
- CSE 445 (Machine Learning and Big Data) or CSE 440 (Artificial Intelligence): Artificial intelligence applications in biology are expanding rapidly. These courses provide the computational background for understanding and contributing to AI-driven biology research.
- CSE 365 (Introduction to Information Assurance) or CSE 469 (Computer and Network Forensics): If your interest is in health informatics or clinical data science, an understanding of data security and privacy is essential given HIPAA regulations.

Declaring the CS Minor:
Step 1: Ensure you have been admitted to ASU and are enrolled in your primary major (Biology).
Step 2: Log into MyASU and navigate to 'My Academics' → 'Degree Programs' → 'Add/Change Minor.'
Step 3: Search for 'Computer Science' minor and select it.
Step 4: If prompted, confirm that you understand the minor requirements.
Step 5: The minor appears in your MyASU degree plan, and an academic advisor is assigned to assist with CS minor planning.

Alternative Consideration — Computational Life Sciences Program:
ASU also offers a BS in Computational Life Sciences (CLS), a dedicated interdisciplinary degree that combines biology and CS. If you are early in your academic career (freshman or sophomore year), it may be worth exploring whether CLS would serve you better than a Biology major + CS minor combination. The CLS program includes required coursework in both fields specifically tailored to bioinformatics applications and may provide a more integrated academic experience. Consult with an advisor in both the Biology and CS departments to compare the two paths.

Career Outcomes with Biology + CS Minor:
- Bioinformatics Scientist (Pharma/Biotech): Analyze genomic and proteomic data using computational tools. Entry-level positions in industry typically pay $65,000-$85,000; senior positions $100,000-$150,000+.
- Computational Biology PhD Programs: Programs at MIT, Stanford, UCSF, Harvard, and many others combine biology and CS. Your dual-background application will be highly competitive.
- Health Data Analyst: Use SQL, Python, and R to analyze clinical trial data, electronic health records, and public health datasets for hospitals, insurance companies, or government agencies.
- Software Engineer at a Life Sciences Company: Companies like Illumina, 10x Genomics, Genentech, and Moderna employ software engineers who understand both programming and biology."""
  },
  {
    "url": "https://students.asu.edu/faq/changing-major-to-cs",
    "label": "FAQ: How do I change my major to Computer Science from another field?",
    "type": "FAQ",
    "content": """Frequently Asked Question: I started at ASU as a Business major but I have realized I want to study Computer Science. I have a 3.2 GPA and have completed 45 credit hours. How do I change my major to CS, and will my Business courses count toward anything?

Overview:
Changing majors to Computer Science is very common at ASU and is entirely possible at any point in your undergraduate career, although the earlier you make the switch, the less it will affect your total time to graduation. With 45 credit hours and a 3.2 GPA, you are in a favorable position to make the switch — your GPA is above the minimum threshold, and 45 credit hours means you have completed roughly one-third of a 120-credit-hour degree, leaving you with enough time to complete the CS requirements without too much delay. This FAQ walks through the change-of-major process, the residency requirements, the fate of your Business coursework, and a realistic timeline for completion.

Can You Change to CS?
The CS program at ASU is a competitive-admission major — students must meet minimum criteria to be admitted to the program. As of the most recent academic year, the criteria for change-of-major admission to the CS BS program include:
- A minimum cumulative GPA of 2.5 (your 3.2 GPA easily meets this threshold).
- Completion of at least one of the CS gateway courses (CSE 110, CSE 205) with a grade of C or better, or demonstrated equivalent preparation.
- If you have not yet taken any CS courses, you will need to complete CSE 110 and CSE 205 at ASU (or demonstrate equivalent knowledge through transfer credit) before the change of major can be officially processed in many cases. Some students are admitted to the program provisionally, subject to passing these gateway courses.

Process for Changing Major:
Step 1 — Explore CS as a Major: Before formally changing your major, take CSE 110 (if you have not already) to confirm your interest and aptitude for computer science. A grade of B or higher in CSE 110 is a strong signal that you will succeed in the CS program.

Step 2 — Schedule an Appointment with CS Advising: Contact the CS&E undergraduate advising office (csugadvising@asu.edu) and schedule a major-change advising appointment. Bring your current ASU transcript and a list of your completed courses. The advisor will conduct a gap analysis — identifying which CS requirements you still need to complete and estimating your revised graduation timeline.

Step 3 — Submit the Change of Major Request: Through MyASU, navigate to 'My Academics' → 'Degree Programs' → 'Change Major.' Select 'Computer Science, BS' as your new program. For some students, this change is processed automatically upon submission; for others (particularly those who have not yet completed CS gateway courses), the request goes to an advisor for review and approval.

Step 4 — Develop a New Degree Plan: Work with your new CS advisor to develop a semester-by-semester degree plan that maps out all remaining CS requirements and accounts for your completed Business coursework. This plan should include a realistic graduation timeline.

What Happens to Your Business Courses?
Your Business courses will not be wasted, but most of them will not count toward the CS major requirements. Here is what happens to them:
- General Education Credit: Many Business courses (economics, communications, social science) overlap with ASU's general education requirements. These courses may fulfill General Studies requirements, reducing the number of general education courses you need to take for the CS degree.
- Free Electives: Credit hours that do not fulfill CS requirements or general education requirements count as free elective credit. The CS degree requires a minimum number of total credit hours for graduation (120), and any ASU credit hours in excess of the specific requirements count as free elective credit toward this total.
- Business Minor: If you completed approximately 18 credit hours of Business coursework, you may have enough to apply for the Business minor, which would formally recognize your prior work in that field and add value to your resume.
- What Business Courses Do NOT Count For: Core CS major requirements (CSE 110, 205, 230, 240, 310, 330, 340, 355, 360, and upper-division CS electives) must be fulfilled with specific CS coursework. Business courses cannot substitute for these unless a specific exception is granted through the Dean's office (which is extremely rare for technical major requirements).

Revised Graduation Timeline:
Here is a realistic analysis based on your situation (45 credit hours completed, switching to CS):
- CSE core requirements you still need: CSE 110 (if not taken), CSE 205, CSE 230, CSE 240, CSE 310, CSE 330, CSE 340, CSE 355, CSE 360, and 18+ credit hours of upper-division CS electives — approximately 39-45 credit hours of CS coursework beyond what you may have already completed.
- Math requirements you may still need: MAT 243 (Discrete Math), MAT 265-267 (Calculus), MAT 343 (Linear Algebra), STP 421 (Probability) — approximately 18-21 credit hours if none of these were taken.
- Total remaining credit hours: Varies significantly based on your Business coursework, but typically 60-75 credit hours of remaining work, suggesting a graduation timeline of 4-5 additional semesters (2 to 2.5 years) if taking 15-16 credit hours per semester.

Financial Aid Considerations: Changing your major extends your graduation timeline, which means more semesters of financial aid. Be mindful of the 150% maximum credit hour limit for financial aid eligibility (180 credit hours for a 120-credit-hour degree). With 45 credit hours already completed and 60-75 remaining, you will graduate with approximately 105-120 total credit hours, well within the 180-hour limit. Students who switch majors multiple times are at higher risk of exceeding this limit.

Taking Your First CS Courses While Still Declared as Business:
You do not need to wait for your change of major to be processed to start taking CS courses. You can enroll in CSE 110 as a Business major (it is an open-enrollment course). Starting your CS journey before the major change is official is a smart strategy — it lets you confirm your interest before committing, and it gets you started on the CS prerequisite chain sooner."""
  }
]

# ─────────────────────────────────────────────────────────────
# Assemble and compute word counts
# ─────────────────────────────────────────────────────────────

all_items = courses + policies + faqs

for item in all_items:
    item["word_count"] = len(item["content"].split())

# Output
with open("asu_catalog_data.json", "w", encoding="utf-8") as f:
    json.dump(all_items, f, indent=2, ensure_ascii=False)

# Print stats
total_words = sum(item["word_count"] for item in all_items)
print(f"Total items: {len(all_items)}")
print(f"  - Courses: {len(courses)}")
print(f"  - Policies: {len(policies)}")
print(f"  - FAQs: {len(faqs)}")
print(f"\nTotal word count: {total_words:,}")
print(f"\nPer-item word counts:")
for item in all_items:
    print(f"  [{item['type'][:1]}] {item['label'][:60]:60s} {item['word_count']:>6,} words")