# Factory Method Design Pattern in Python

## Overview

The Factory Method Pattern is a creational design pattern that defines an interface for creating objects while allowing subclasses to decide which concrete object to instantiate.

Instead of having a single factory responsible for creating all objects, each concrete factory is responsible for creating one specific product.

This pattern promotes extensibility, reduces coupling, and follows the Open/Closed Principle.

---

## Problem

Consider a document generation system that supports multiple document types:

* PDF Document
* Excel Document
* Word Document

As the application grows, directly creating objects inside the client can make the code difficult to maintain and extend.

```python
document = PDFDocument()
```

The client becomes tightly coupled to concrete implementations.

---

## Solution

The Factory Method Pattern introduces dedicated factories for creating specific products.

Instead of creating documents directly, the client works with factories.

```python
factory = PDFFactory()

document = factory.create_document()
```

The factory decides which object should be created.

---

## Project Structure

```text
factory_method_pattern/

│
├── documents/
│   ├── document.py
│   ├── pdf_document.py
│   ├── excel_document.py
│   └── word_document.py
│
├── factories/
│   ├── document_factory.py
│   ├── pdf_factory.py
│   ├── excel_factory.py
│   └── word_factory.py
│
├── main.py
│
└── README.md
```

---

## Components

### Product Interface

Defines a common contract for all document types.

```text
Document
```

---

### Concrete Products

Actual implementations of the product.

```text
PDFDocument
ExcelDocument
WordDocument
```

Each document implements its own `generate()` method.

---

### Factory Interface

Defines the contract for all factories.

```text
DocumentFactory
```

---

### Concrete Factories

Factories responsible for creating specific products.

```text
PDFFactory
ExcelFactory
WordFactory
```

Each factory creates exactly one document type.

---

## Flow Diagram

```text
Client
   |
   v
Concrete Factory
   |
   v
Concrete Product
   |
   v
Use Product
```

### Example

```text
Client
   |
   v
PDFFactory
   |
   v
PDFDocument
   |
   v
generate()
```

---

## Pattern Workflow

1. Client selects a document type.
2. Appropriate factory is chosen.
3. Factory creates the document object.
4. Document is returned to the client.
5. Client uses the document.

```text
Choose Factory
       |
       v
Create Product
       |
       v
Return Product
       |
       v
Use Product
```

---

## Benefits

### Open for Extension

New document types can be added without modifying existing factories.

Example:

* PowerPointDocument
* HTMLDocument
* MarkdownDocument

---

### Reduced Coupling

The client depends on abstractions instead of concrete implementations.

---

### Better Maintainability

Object creation logic remains isolated inside factories.

---

### Improved Scalability

The system grows by adding new factories instead of modifying existing code.

---

## Real-World Applications

* Document generation systems
* Database drivers
* Payment gateways
* Cloud provider integrations
* AI/ML model providers
* UI component creation

---

# Simple Factory vs Factory Method

These patterns are often confused because both deal with object creation.

---

## Simple Factory

A single factory creates multiple products.

```text
VehicleFactory
      |
      +--> Car
      +--> Bike
      +--> Truck
```

### Example

```python
vehicle = VehicleFactory.create_vehicle("car")
```

The factory uses conditions to decide which object to create.

```python
if vehicle_type == "car":
    return Car()

elif vehicle_type == "bike":
    return Bike()
```

### Characteristics

* One factory
* Many products
* Uses conditional logic
* Easy to implement
* Harder to extend as products increase

---

## Factory Method

Multiple factories exist.

Each factory creates one product.

```text
CarFactory
     |
     +--> Car

BikeFactory
     |
     +--> Bike

TruckFactory
     |
     +--> Truck
```

### Example

```python
factory = CarFactory()

vehicle = factory.create_vehicle()
```

### Characteristics

* Many factories
* One product per factory
* No large conditional statements
* Easier to extend
* Better adherence to Open/Closed Principle

---

## Visual Comparison

### Simple Factory

```text
Client
   |
   v
Single Factory
   |
--------------------
|        |         |
Car     Bike     Truck
```

---

### Factory Method

```text
Client
   |
   v
Factory Interface
   |
--------------------------------
|              |              |
CarFactory  BikeFactory  TruckFactory
|              |              |
Car          Bike          Truck
```

---

## When to Use

### Use Simple Factory When

* The number of products is small.
* Simplicity is more important than extensibility.
* Object creation logic is unlikely to change frequently.

---

### Use Factory Method When

* New product types are expected in the future.
* The application should be easily extensible.
* You want to follow the Open/Closed Principle.

---

## Key Takeaway

The Factory Method Pattern delegates object creation to specialized factories, allowing the system to grow without modifying existing code.

### Memory Trick

```text
Simple Factory
    ↓
One Factory
Many Products


Factory Method
    ↓
Many Factories
One Product Each
```

or simply:

```text
Simple Factory  = Centralized Creation

Factory Method = Specialized Creation
```
