---
title: "Unit 3 Knowledge Representation"
sidebar_label: "Unit 3: Knowledge Representation"
---

Knowledge means what a system knows. Representation means how that knowledge is stored. This unit explains facts, rules, logic, and knowledge diagrams.

Read [01 Important Topics and Repeated Questions](./important-topics.md) for the counts. Use [04 Easy Word Meanings](./word-meanings.md) for symbols and terms.

## Answer 1 Knowledge representation and knowledge based agents {#answer-1-knowledge-representation-and-knowledge-based-agents}

**Study first:** General knowledge representation was asked in 3 papers. The three agent levels were asked in November 2023.

**Question:** Explain knowledge representation, its methods, and its useful properties. Explain three levels of a knowledge based agent.

### Meaning {#meaning}

Knowledge representation, or **KR**, means storing facts and rules in a form that a computer can use.

A **knowledge base** is the stored set of facts and rules. **Reasoning** means using them to reach new conclusions.

Example facts: Asha is a student. Every student has a library card. Reasoning gives a new conclusion: Asha has a library card.

### Main methods {#main-methods}

| Method | Easy meaning | Example |
| --- | --- | --- |
| Logic | Write facts and rules using symbols | `Student(Asha)` |
| Production rules | Use IF THEN statements | IF student, THEN has card |
| Semantic network | Join named ideas with links | Asha → is a → Student |
| Frames | Keep related values in named fields | Student frame with name and roll |
| Scripts | Describe the usual order of events | A restaurant visit |

A system can use more than one method. The best form depends on the kind of knowledge and reasoning needed.

### Good properties {#good-properties}

1. **Representational adequacy:** it can store the kinds of facts we need.
2. **Inferential adequacy:** it can help derive new facts.
3. **Inferential efficiency:** it supports useful reasoning without too much work.
4. **Acquisitional efficiency:** new knowledge can be added or changed easily.

These long names are common exam terms. Their simple meanings are: store enough, derive answers, reason efficiently, and update easily.

The knowledge should also be clear and as consistent as possible. Consistent means that its statements do not contradict one another under the chosen rules.

### Knowledge based agent {#knowledge-based-agent}

An agent takes information from its surroundings and chooses actions. A knowledge based agent uses stored facts and rules to make those choices.

```text
Observe → add facts → reason with knowledge → choose action → act
```

### Three description levels {#three-description-levels}

| Level | What it explains | Library example |
| --- | --- | --- |
| Knowledge level | What the agent knows and wants | It knows who is a student and wants to decide card access |
| Logical level | The statements used to express that knowledge | `Student(Asha)` and a student-card rule |
| Implementation level | The actual program and data structures | Store rules in lists and run a matching procedure |

The knowledge level talks about meaning. The logical level chooses the form of the statements. The implementation level gives working code.

### Importance and limits {#importance-and-limits}

A clear representation makes reasoning easier to check. It also helps people update a system. But missing facts or wrong rules can cause wrong answers. Some real-world ideas are hard to express using simple fixed rules.

**For 10 to 15 marks:** Define KR and the knowledge base, compare methods, explain the four properties, show the agent cycle, and explain the three levels using one example.

## Answer 2 First order logic quantifiers Horn clauses and models {#answer-2-first-order-logic-quantifiers-horn-clauses-and-models}

**Study first:** First-order logic appears in 4 papers. Horn clauses appear in 2 papers.

**Question:** Explain first-order logic, atomic and complex sentences, quantifier rules, Horn clauses, and models.

### Meaning {#meaning-1}

First-order logic, or **FOL**, describes objects, their properties, and relations between them. It uses names, variables, and clear rules.

A **predicate** says something about an object. `Student(Asha)` says Asha is a student. `Likes(Asha, Tea)` gives a relation between Asha and tea.

### Basic parts {#basic-parts}

| Part | Meaning | Example |
| --- | --- | --- |
| Constant | Name of a particular object | `Asha` |
| Variable | Can stand for an object | `x` |
| Predicate | A property or relation | `Student(x)` |
| Function | Gives an object from other objects | `MotherOf(x)` |
| Quantifier | Says how many objects a statement concerns | `∀`, `∃` |

An **atomic sentence** has one predicate with its terms, such as `Student(Asha)`. A **complex sentence** joins or changes sentences using logic signs.

### Useful signs {#useful-signs}

```text
¬P       not P
P ∧ Q    P and Q
P ∨ Q    P or Q
P → Q    if P then Q
∀x       for every x
∃x       there is at least one x
```

For example, `∀x (Student(x) → HasCard(x))` means every student has a card.

`∃x Student(x)` means at least one student exists. It does not mean every object is a student.

### Main inference rules {#main-inference-rules}

**Universal instantiation:** use a rule about everyone for one person. From `∀x (Student(x) → HasCard(x))`, get `Student(Asha) → HasCard(Asha)`.

**Modus ponens:** from `P` and `P → Q`, conclude `Q`. With `Student(Asha)`, we can conclude `HasCard(Asha)`.

**Existential instantiation:** for an existing but unnamed object, use a new name. From `∃x Student(x)`, write `Student(k)` for a fresh name k. Do not assume k is a person already named in the knowledge base.

**Universal generalisation:** if a property is proved for an arbitrary object, without special assumptions about it, we may state it for all objects.

**Existential generalisation:** from `Student(Asha)`, conclude `∃x Student(x)`.

The restrictions matter. One named student's property does not prove that every student has it.

### Horn clauses {#horn-clauses}

A **literal** is a statement or its negation. A clause joins literals with OR. A **Horn clause** has at most one positive literal. Positive here means the statement is not written with NOT.

```text
¬Student(x) ∨ HasCard(x)
```

This is the same rule as `Student(x) → HasCard(x)`. A clause with exactly one positive literal is a definite clause. Facts can also be Horn clauses. This form is useful in rule-based reasoning and logic programming.

### Models {#models}

A model gives the objects and meanings that make a set of statements true.

Let the objects be Asha and Ravi. Let both be students and both have cards. Then the rule “every student has a card” is true in this model. If Ravi is a student without a card, the rule is false in that interpretation.

**For 10 to 15 marks:** Define FOL, explain its parts and signs, give atomic and complex examples, show quantifier rules, and add Horn clauses or models as requested.

## Answer 3 Skolemization {#answer-3-skolemization}

**Study next:** Directly asked in November 2023 Q5a.

**Question:** Explain Skolemization with examples.

### Meaning {#meaning-2}

Skolemization removes “there exists” variables from a logic formula by using new names or functions. It is used while preparing statements for automated proof.

The sign `∃` means at least one exists. The sign `∀` means for every one.

We must keep track of which objects the unknown object may depend on. That decides whether we need a constant or a function.

### New constant {#new-constant}

Consider:

```text
∃x Student(x)
```

It says that some student exists. We can name one such object with a new constant k:

```text
Student(k)
```

k must be a new name. We must not choose a name that already has another fixed meaning.

### New function {#new-function}

Consider:

```text
∀x ∃y Parent(y, x)
```

It says every x has some parent y. Different people may have different parents. So use a new function `f(x)`:

```text
∀x Parent(f(x), x)
```

`f(x)` stands for a suitable parent for that x. We do not need to know the person's actual name.

Using one fixed k here would wrongly force one shared chosen parent for everyone.

### Order matters {#order-matters}

Compare `∃y ∀x Knows(x,y)`. This says one y is known by everyone. The y is chosen before x, so a new constant works:

```text
∀x Knows(x, k)
```

For `∀x ∃y Knows(x,y)`, the chosen y may depend on x. Use `Knows(x,f(x))` instead.

### Steps in proof preparation {#steps-in-proof-preparation}

1. Remove IF THEN signs using `P → Q` as `¬P ∨ Q`.
2. Move NOT signs inward with the correct logic rules.
3. Rename variables so separate uses do not clash.
4. Find each existential variable and its earlier universal variables.
5. Replace it with a new constant or a function of those universal variables.
6. Remove the existential quantifier.
7. Continue conversion into clauses for resolution.

### Worked example {#worked-example}

Every student reads some book:

```text
∀x (Student(x) → ∃y (Book(y) ∧ Reads(x,y)))
```

A suitable y depends on x. Replace y with `f(x)`. The resulting clauses are:

```text
¬Student(x) ∨ Book(f(x))
¬Student(x) ∨ Reads(x,f(x))
```

### Important point {#important-point}

Skolemization preserves whether the statements can have a model, with suitable meanings for the new names. It is not simply an identical formula written with different symbols. A Skolem function is a logical name, not a program that must calculate a real answer.

**For 10 to 15 marks:** Define the purpose, explain constant and function cases, show how quantifier order changes the result, give steps, and work through the book example.

Reference for the formal conversion: [Stanford logic lesson on resolution](https://logical.stanford.edu/intrologic/sections/section_14.html?section=4).

## Answer 4 Unification and resolution {#answer-4-unification-and-resolution}

**Study next:** Unification was directly asked in June 2025 Q3b. Resolution is a related syllabus topic.

**Question:** What is unification and why is it useful? Show how it supports resolution.

### Unification meaning {#unification-meaning}

Unification finds values for variables that make two expressions match. The replacement list is called a **substitution**.

For example:

```text
Knows(x, Ravi)
Knows(Asha, y)
```

The substitution `{x=Asha, y=Ravi}` makes both expressions `Knows(Asha,Ravi)`.

A **most general unifier**, or MGU, makes only the needed replacements. It does not add unnecessary fixed choices.

### Steps {#steps}

1. Check that the outer predicate or function names match.
2. Check that they have the same number of inputs.
3. Compare corresponding terms.
4. Matching constants need no change.
5. A variable may be replaced with a suitable term.
6. Apply each replacement throughout the remaining expressions.
7. Fail if two fixed terms conflict.
8. In ordinary finite-term logic, reject a variable inside its own replacement.

The last check is the **occurs check**. For example, `x = f(x)` would require an endless nested term. It is not allowed in standard finite-term unification.

### Success and failure examples {#success-and-failure-examples}

| Pair | Result |
| --- | --- |
| `P(x)` and `P(Asha)` | Match using x=Asha |
| `P(x,x)` and `P(Asha,Ravi)` | Fail if Asha and Ravi are different constants |
| `P(x)` and `Q(x)` | Fail: different predicate names |
| `P(x)` and `P(f(x))` | Fail the occurs check |

### Why useful {#why-useful}

Rules use variables because they apply to many objects. Unification lets a rule match a particular fact. It is used in logic proof, rule systems, and logic programming.

### Resolution meaning {#resolution-meaning}

Resolution combines clauses that contain opposite forms of a matching statement. It removes the matched pair and keeps the remaining parts.

For a simple example, from `P ∨ Q` and `¬P ∨ R`, derive `Q ∨ R`.

To prove a goal by contradiction, add the opposite of the goal and try to derive an empty clause. The empty clause means a contradiction.

### Worked proof {#worked-proof}

Facts and rule:

```text
Student(Asha)
∀x (Student(x) → HasCard(x))
```

Goal: `HasCard(Asha)`.

Convert the rule to `¬Student(x) ∨ HasCard(x)`. Add the opposite goal, `¬HasCard(Asha)`.

1. Unify `Student(x)` with `Student(Asha)` using x=Asha.
2. Resolve the fact with the rule. Get `HasCard(Asha)`.
3. Resolve this with `¬HasCard(Asha)`.
4. Get the empty clause.

So the facts and rule support the goal. The opposite goal caused the contradiction.

**For 10 to 15 marks:** Define substitution and MGU, give the steps and failure cases, explain usefulness, and show the full resolution proof.

## Answer 5 Semantic networks and partitioned semantic nets {#answer-5-semantic-networks-and-partitioned-semantic-nets}

**Study first:** Semantic networks appear in 4 papers. The partitioned-net sentence is from June 2025.

**Question:** Explain semantic networks and draw a partitioned net for the given sentence.

### Meaning {#meaning-3}

A semantic network stores knowledge using nodes and labelled links. A node stands for an object or idea. A link shows a relation.

```text
Asha ──instance of──> Student ──is a──> Person
Asha ──studies──────> AI
Person ──has────────> Name
```

“Instance of” links one object to a class. “Is a” links a smaller class to a wider class. These links have different roles.

### Main parts {#main-parts}

1. Nodes for objects and classes.
2. Links for relations.
3. Labels that explain the relation.
4. Properties such as colour, name, or role.
5. Inheritance links for shared properties.

Inheritance means a lower class can use a property of a higher class. If all students are people, a student can share suitable person properties.

Some properties are defaults, which allow exceptions. Do not treat a default such as “birds usually fly” as an exception-free rule.

### Partitioned networks {#partitioned-networks}

A simple network may not clearly show “every” and “some”. A **partitioned semantic net** adds separate boxes or spaces. They show the scope of variables and quantified statements.

Scope here means where a variable and its meaning apply. The boxes help stop one example from being mistaken for a rule about everyone.

### Exact old-paper sentence {#exact-old-paper-sentence}

The paper gives: “God help those who help themselves.” Treat it as a formal statement to represent, rather than a claim we need to prove.

Interpret it as: for every person x, if x helps x, God helps x.

```text
∀x ((Person(x) ∧ Helps(x,x)) → Helps(God,x))
```

A clear partitioned form is:

```text
Outer space: God

Universal space: for every person x
    Condition space:
        H1 is a helping event
        H1 agent = x
        H1 receiver = x
                 |
                 | implies
                 v
    Result space:
        H2 is a helping event
        H2 agent = God
        H2 receiver = x
```

The two uses of x in the condition are the same person. The x in the result must also be that same person. H1 and H2 are event descriptions, not extra universally chosen people.

### Good points and limits {#good-points-and-limits}

Networks are easy to view and good for related concepts. They show class links and shared properties clearly.

But link meanings must be defined. A plain drawing alone may not specify a complete logic. Quantifiers, exceptions, and large networks can make the picture difficult. Partitioning adds useful detail but also makes it larger.

**For 10 to 15 marks:** Define parts, draw a simple network, explain inheritance, then give the quantified sentence and partitioned diagram with a line-by-line explanation.

## Answer 6 Frames value inheritance and comparison with rules {#answer-6-frames-value-inheritance-and-comparison-with-rules}

**Study next:** Frames appear in May and December 2024.

**Question:** Explain frames and their use in KR. Compare frame-based and production-based systems.

### Meaning {#meaning-4}

A **frame** is a structured record for an object or situation. It keeps values in named fields called **slots**.

For example, a Student frame can keep name, roll, course, and fees. A slot may have a value, a default, or a procedure for finding the value.

### Example {#example}

```text
Frame: Person
    has-name: yes
    number-of-legs: 2 by default

Frame: Student
    is-a: Person
    course: MCA

Frame: Asha
    instance-of: Student
    roll: 101
    name: Asha
```

Asha can use properties from Student and Person. This is **value inheritance**. A more specific stored value can replace a general default when the frame system allows it.

A default is an ordinary starting assumption, not an unbreakable truth. For example, the default number of legs may have exceptions.

### Frame parts {#frame-parts}

| Part | Meaning |
| --- | --- |
| Frame name | Identifies the record |
| Slot | Names a property |
| Slot value | Gives its current value |
| Default | Value used when no specific value is given |
| Facet | Extra information about a slot, such as allowed values |
| Parent link | Gives shared properties |

Some frame systems also attach small procedures that run when a value is requested or changed. These are implementation choices, not a feature every simple frame must have.

### Compare with production rules {#compare-with-production-rules}

| Point | Frame system | Production system |
| --- | --- | --- |
| Main form | Slots and values | IF THEN rules |
| Good for | Describing objects and situations | Describing conditions and conclusions |
| Shared information | Parent links and defaults | General rules |
| Example | Student with roll and course | IF student, THEN allow a service |
| Main risk | Unclear default exceptions | Rule clashes or repeated firing |

Both can be used together. A rule may read a frame slot and change another slot.

### Related syllabus forms {#related-syllabus-forms}

A **script** describes a usual event order. A restaurant script can have entering, sitting, ordering, eating, paying, and leaving. It helps fill ordinary missing details, but unusual visits can break the expected order.

**Conceptual dependency** describes an action using basic meaning relations rather than only the exact words. For example, “Asha gave Ravi a book” can show a transfer of possession from Asha to Ravi. Two sentences with the same meaning may share a similar representation.

These are supporting syllabus points. They do not have direct questions in the five papers.

**For 10 to 15 marks:** Define frames, explain slots and defaults, draw the example, explain inheritance, and compare with production rules. Add scripts or conceptual dependency only if asked.
