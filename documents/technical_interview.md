# Technical Interview Questions and Study Notes

This original study guide summarizes common technical interview topics. It is
for practice and is not a substitute for checking a language's documentation.

## Data structures and algorithms

### Arrays and lists

An array or list stores items in an ordered sequence. Index access is usually
fast, while inserting or removing an item in the middle may require shifting
other items. Explain which operations your solution uses and why.

### Hash maps

A hash map stores key-value pairs. It is useful for quick lookups, counting
items, and checking whether a value has been seen. Average lookup is commonly
described as O(1), though collisions can affect performance.

### Stacks and queues

A stack follows last-in, first-out order. A queue follows first-in, first-out
order. Stacks can help with parsing or undo operations; queues can help process
work in arrival order or traverse a graph breadth-first.

### Big O

Big O describes how an algorithm's resource use grows as its input grows.
For example, scanning every item once is O(n); comparing every pair is often
O(n²). State the input size and explain the dominant operation.

## Object-oriented programming

### Encapsulation

Encapsulation keeps an object's data and the operations that manage it
together. It helps protect valid state and gives other code a clear interface.

### Inheritance

Inheritance lets a class reuse or specialize behavior from a parent class.
Use it when the relationship is genuinely an “is-a” relationship; composition
can be clearer when one object simply uses another.

### Polymorphism

Polymorphism allows different object types to respond to the same operation
through a shared interface. For example, different notification classes might
each implement `send()` while the caller uses the same method name.

### Abstraction

Abstraction exposes the important operations while hiding implementation
details. An interface or abstract class can describe what a component does
without requiring callers to know how it does it.

## Databases and web fundamentals

### Primary and foreign keys

A primary key uniquely identifies a row. A foreign key refers to a row in
another table and can help preserve relationships between records.

### HTTP methods

GET reads a resource, POST submits data or creates a resource, PUT replaces a
resource, PATCH updates part of a resource, and DELETE removes a resource.
An API should validate input and return an appropriate status code.

### SQL injection

SQL injection happens when untrusted input is treated as part of an SQL
statement. Use parameterized queries so values remain data rather than SQL
instructions.

## Answering a technical question

1. Clarify assumptions and constraints.
2. Describe a straightforward approach.
3. Explain the data structures and important steps.
4. Discuss time and space complexity when relevant.
5. Test a normal case and an edge case.
6. Mention trade-offs and possible improvements.
