# Lesson: Python Variables, Data Types, and Collections
*Welcome to the Python Fundamentals Masterclass! As your AI Engineering Mentor, I have compiled this comprehensive, easy-to-follow guide to help you master variables, base data types, and collections.*

---

## 📄 One-Page Cheat Sheet

```
Variable ──► Stores Data (A labelled container in memory)

┌────────────────────────────────────────────────────────┐
│ DATA TYPES                                             │
├────────────────────────────────────────────────────────┤
│ String (str)      ──► Text ("hello")                   │
│ Integer (int)     ──► Whole Number (42)                │
│ Float (float)     ──► Decimal (3.14)                   │
│ Boolean (bool)    ──► True/False (True)                │
└────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────┐
│ COLLECTIONS                                            │
├────────────────────────────────────────────────────────┤
│ List (list)       ──► Ordered & Mutable ([1, 2, 2])    │
│ Dictionary (dict) ──► Key-Value Lookup ({"key": "val"})│
│ Tuple (tuple)     ──► Fixed & Immutable ((x, y))        │
│ Set (set)         ──► Unique & Unordered ({1, 2, 3})   │
└────────────────────────────────────────────────────────┘
```

---

## 📦 1. Variables and Data Types

### What is a Variable?
A variable is a named storage container in your computer's memory. Imagine a drawer with a sticky label on it. You can place items inside the drawer, retrieve them, or swap them out for something else later.

```python
# 'age' is the variable (the labeled drawer), and 25 is the data inside it
age = 25
```

### The Four Primitive Data Types

#### 1. String (`str`) → Text
* **What it is:** A sequence of characters wrapped in single or double quotes.
* **Industry Example:** Storing a user's email address or prompt messages.
* **Code:** `user_email = "alice@company.com"`

#### 2. Integer (`int`) → Whole Number
* **What it is:** A number without decimal places, positive or negative.
* **Industry Example:** Tracking token counts or database entry IDs.
* **Code:** `token_count = 1205`

#### 3. Float (`float`) → Decimal
* **What it is:** A number that contains a fractional decimal part.
* **Industry Example:** Calculating latency times or cost estimations.
* **Code:** `api_cost_usd = 0.0015`

#### 4. Boolean (`bool`) → True/False
* **What it is:** A state variable that can only represent `True` or `False`.
* **Industry Example:** Checking if an API call was successful.
* **Code:** `is_success = True`

---

## 🗄️ 2. Python Collections (Structures)

When you need to store groups of variables together, you use **Collections**.

```mermaid
graph TD
    subgraph Python Collections
        List["List<br>Ordered Sequence<br>['apple', 'banana']"]
        Dict["Dictionary<br>Key-Value Map<br>{'id': 101}"]
        Tuple["Tuple<br>Fixed/Immutable<br>(latitude, longitude)"]
        Set["Set<br>Unique Elements<br>{'tagA', 'tagB'}"]
    end
```

### 1. List (`list`) → The Ordered Queue
* **Key Traits:** Items keep their insertion order; can contain duplicates; mutable (can add/remove items).
* **When to use:** Storing sequential data (e.g., chat message history).
* **Code:**
  ```python
  chat_history = ["Hi bot", "Hello human", "How are you?"]
  ```

### 2. Dictionary (`dict`) ⭐ → The Key-Value Directory
* **Key Traits:** Maps unique keys to specific values. Extremely fast lookup time.
* **When to use:** Managing structured records, user metadata, or API payloads.
* **Code:**
  ```python
  user_profile = {
      "username": "coder_99",
      "premium_tier": True,
      "login_count": 48
  }
  ```

### 3. Tuple (`tuple`) → The Unchangeable Record
* **Key Traits:** Ordered list that cannot be edited or modified once created (immutable).
* **When to use:** Values that must remain grouped and read-only (e.g., database configs, GPS coordinates).
* **Code:**
  ```python
  warehouse_location = (47.6062, -122.3321)  # (Latitude, Longitude)
  ```

### 4. Set (`set`) → The Unique Registry
* **Key Traits:** Unordered group of elements that automatically filters out duplicates.
* **When to use:** Finding unique tags, logging distinct active user IDs, or performing intersection audits.
* **Code:**
  ```python
  active_categories = {"engineering", "finance", "engineering"}  # Resolves to {"engineering", "finance"}
  ```

---

## ✏️ 3. Quick Quiz

1. **Which collection should you use if you need to guarantee that no duplicate elements are stored?**
   * A) List
   * B) Set
   * C) Tuple
   * D) Dictionary

2. **What happens if you try to modify the second element of a Tuple like: `my_tuple[1] = "new"`?**
   * A) It succeeds and updates the tuple.
   * B) It duplicates the tuple.
   * C) It raises a `TypeError` (immutability error).
   * D) It converts the tuple into a List automatically.

3. **Which data structure is best suited for storing API response configurations where values are looked up by specific text identifiers?**
   * A) Tuple
   * B) Set
   * C) List
   * D) Dictionary

4. **What is the default data type of the expression `x = 5.0`?**
   * A) Integer
   * B) Float
   * C) String
   * D) Boolean

---

## 💻 4. Mini-Project: Smart Inventory Manager

Navigate to the [mini_project/](file:///d:/AI-Agent-Mastery/02_Python/Variables_DataTypes_Collections/mini_project) folder to run the CLI inventory analyzer.

### Project Goals:
* **Primitive Types:** Manipulate strings, ints, floats, and booleans.
* **Lists:** Manage order queues of transactions.
* **Dictionaries:** Hold item details (price, stock).
* **Tuples:** Store coordinates of storage locations.
* **Sets:** Keep track of unique category tags.

---
*Quiz Answers: 1. B | 2. C | 3. D | 4. B*
