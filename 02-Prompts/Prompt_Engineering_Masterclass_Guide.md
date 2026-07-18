# Masterclass: Prompt Engineering from Beginner to Advanced
*Welcome to the Prompt Engineering Masterclass. As your Senior Prompt Engineering Expert, I have created this comprehensive guide to help you build production-grade prompts for complex LLM applications.*

---

## 🏗️ 1. The Anatomy of a Professional Prompt

A common mistake is treating an LLM prompt like a Google search or a casual chat. In production systems, a prompt is a structured piece of software configuration. A professional prompt contains up to seven distinct components:

```
┌─────────────────────────────────────────────────────────────┐
│ 1. PERSONA/ROLE     - "You are a Senior Security Auditor."  │
├─────────────────────────────────────────────────────────────┤
│ 2. CONTEXT/SCOPE    - "We are reviewing a Node.js API."     │
├─────────────────────────────────────────────────────────────┤
│ 3. INSTRUCTIONS     - "Analyze the code block for SQLi."    │
├─────────────────────────────────────────────────────────────┤
│ 4. CONSTRAINTS      - "Do NOT suggest external packages."   │
├─────────────────────────────────────────────────────────────┤
│ 5. INPUT DATA       - "<code_snippet> ... </code_snippet>"  │
├─────────────────────────────────────────────────────────────┤
│ 6. FEW-SHOT EXAMPLES - "Input: X -> Output: Y"             │
├─────────────────────────────────────────────────────────────┤
│ 7. OUTPUT FORMAT    - "Respond strictly in JSON format."    │
└─────────────────────────────────────────────────────────────┘
```

1. **Persona/Role (Who):** Tells the model what domain expertise and tone to apply.
2. **Context/Scope (Why & Where):** Establishes the background and boundaries.
3. **Instructions/Task (What):** The main action verbs describing what the model must execute.
4. **Constraints (Guardrails):** Explicit instructions on what the model **must not** do.
5. **Input Data (The Payload):** The raw content to be processed (bracketed by clear delimiters).
6. **Few-Shot Examples (In-Context Learning):** Illustrates the target input-output mapping.
7. **Output Formatting (The Schema):** Directs the model on how to organize the final output (JSON, Markdown table, CSV).

---

## 🏷️ 2. Why Prompt Structure Matters

Modern models are trained on massive datasets where structured markup (Markdown headings, XML tags, JSON) is common. Using structured tags provides several critical advantages:

* **Clear Boundaries:** XML tags like `<input_code>` and `</input_code>` prevent the model from confusing user-submitted code with instructions (preventing Prompt Injection).
* **Attention Guidance:** LLMs focus more attention on headers and tagged sections.
* **Predictable Output:** Delimiting output blocks makes it easy for backend code (regex or JSON parsers) to extract the results cleanly.

---

## 🔄 3. Advanced Prompting Techniques

### Role Prompting (Persona Definition)
Assigning a role changes the internal probability distribution of the model's output tokens. 
* *Instead of:* "Tell me how to write an API."
* *Use:* "You are a Principal Solutions Architect. Design a scalable, stateless REST API architecture using Go and PostgreSQL."

### Context Prompting
Providing high-fidelity context eliminates assumptions. Always specify version numbers, libraries, and environmental limitations.
* *Example:* "Target Environment: Node.js v20 (LTS), deployed on AWS Lambda (read-only filesystem, 512MB RAM limit)."

### Few-Shot Prompting (In-Context Learning)
Few-shot prompting is providing 1-3 completed examples of the task inside the prompt. This is the single most powerful way to align formatting and logic without fine-tuning.

```markdown
EXAMPLE 1:
Input: "The engine noise is deafening and it vibrates a lot."
Analysis: {"category": "mechanical", "severity": "high"}
----
EXAMPLE 2:
Input: "The left signal light is cracked."
Analysis: {"category": "body", "severity": "low"}
----
Input: {user_input}
Analysis: 
```

### Output Formatting & Schema Enforcement
To parse LLM outputs programmatically, instruct the model to output structured formats (like JSON) and explicitly define the JSON keys.

---

## ⚖️ 4. Bad vs. Good Prompts: Industry Comparisons

### Scenario: Code Security Audit

#### ❌ The Bad Prompt
> *"Look at this code and tell me if it has any security problems. Don't write too much."*
>
> **Why it fails:** 
> * No role assigned (guesses security expertise level).
> * "Problems" is subjective.
> * "Don't write too much" is vague (the model doesn't know if "too much" means 1 paragraph or 10 lines).
> * The code is just pasted below, which could lead to syntax confusion.

####  The Good Prompt (Structured XML)
> ```markdown
> You are a Lead DevSecOps Engineer specializing in OWASP Top 10 vulnerabilities.
> 
> TASK:
> Analyze the user-submitted Python code inside the `<code_block>` tags below for SQL injection (SQLi) vulnerabilities.
> 
> CONSTRAINTS:
> 1. Only report valid vulnerabilities. Do not guess.
> 2. If no SQL injection vulnerability exists, return: {"vulnerable": false}.
> 
> INPUT CODE:
> <code_block>
> query = f"SELECT * FROM users WHERE username = '{user_input}'"
> db.execute(query)
> </code_block>
> 
> OUTPUT FORMAT:
> Respond strictly in a valid JSON object with these keys:
> - vulnerable: boolean
> - line_number: integer or null
> - explanation: string explaining the vulnerability
> - fix: string showing the safe code snippet
> ```

---

## ✏️ 5. Practical Exercises & Interview Preparation

Go to the [mini_project/](file:///d:/AI-Agent-Mastery/04_Prompts/Prompt_Engineering_Masterclass/mini_project) folder in your workspace to complete the prompt refactoring code labs.

### Interview Prep Questions

1. **What are few-shot examples and why are they preferred over verbose instructions?**
   * *Answer:* Few-shot examples show the model exactly what output pattern is expected, bypassing the ambiguity of language. Verbose instructions can lead to conflicting guidelines, while examples provide clear structural patterns.

2. **Why do we use XML tags (like `<data>...</data>`) instead of plain text separators?**
   * *Answer:* XML tags are rare in normal user text, making it easy for the model to distinguish between the developer's instructions and the raw user data. This significantly reduces prompt injection risks and formatting errors.

3. **How does adding a Persona ("You are a...") improve LLM output?**
   * *Answer:* It biases the LLM's probability tables towards tokens and structures found in professional, high-quality documents associated with that role. It sets the baseline quality level and vocabulary.
