# Design Patterns in Python

## Motivation

This repository is for practicing the use of design patterns in Python. 
The goal is to create semi-realistic usage examples for each pattern to better understand their application in 
real-world scenarios.

## Table of Contents

This section provides an overview and quick navigation to the different categories of design patterns covered in this 
repository.

*   [Creational Patterns](#creational-patterns)
*   [Structural Patterns](#structural-patterns)
    *   [Facade](#facade)
*   [Behavioral Patterns](#behavioral-patterns)
    *   [Strategy](#strategy)

## Creational Patterns

*(Coming soon)*

## Structural Patterns

### Facade
<details>

[Concept example](src/structural_patterns/facade/concept.py)
[Semi-realistic example](src/structural_patterns/facade/main.py)

**Goal:** Provide a simple, single entry point to a complex system

**Why:**
*   To hide the complexity of a system and provide a more user-friendly interface.
*   Decouples the client from the internal workings of the system, making it easier to modify the system later.

**How:** 

A **Facade** class provides a simple interface and delegates the client's requests to the appropriate objects within the
complex **Subsystem**. The client only interacts with the Facade, not the underlying subsystem.
</details>

## Behavioral Patterns

Behavioral patterns are concerned with algorithms and the assignment of responsibilities between objects.

### Strategy 
<details>

[Concept example](src/creational_patterns/strategy/concept.py)
[Semi-realistic example](src/creational_patterns/strategy/main.py)


**Goal:** Easily swap different algorithms at runtime

**Why:**
*   Avoid complex `if-else` statements.
*   Add new algorithms without changing existing code.
*   Keep algorithm details separate from the code that uses them.

**How:** 

A **Context** (the user) holds a **Strategy Interface** (a common method) which is implemented by various 
**Concrete Strategies** (the actual algorithms).
</details>
