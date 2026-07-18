# Study Reviews & Quizzes
*A consolidated test-prep revision database containing core technical quizzes and interview questions from our AI Engineering Bootcamp.*

---

## 🧠 Module 1: LLM Internals & Attention Math

### Quiz
1. **How does an LLM store its knowledge?**
   * *Answer:* In the connection weights (parameters) between neurons, learned during pre-training.
2. **What is a token?**
   * *Answer:* A sub-word unit representing text fragments. On average, 1 word ≈ 1.3 tokens.
3. **Why do LLMs hallucinate?**
   * *Answer:* Because they are predicting the statistically most probable next token based on learned connections, not querying a verified database of facts.

### Interview Questions
1. **Explain the purpose of dividing the dot product by $\sqrt{d_k}$ in self-attention.**
   * *Answer:* Scaling by $\sqrt{d_k}$ prevents the dot products from growing excessively large for deep dimensions, which would cause the softmax activation function to have very small gradients (vanishing gradient problem).
2. **What is KV Caching and why is it used?**
   * *Answer:* In autoregressive generation, keys and values of past tokens are static. Storing them in a buffer (KV Cache) avoids recalculating them at each turn, reducing sequence time complexity from $O(N^2)$ to $O(N)$.

---

## 🏷️ Module 2: System vs. User Prompts & Prompt Engineering

### Quiz
1. **What is a System Prompt?**
   * *Answer:* The global instructions that set the LLM's identity, parameters, tone, and security rules.
2. **What is a User Prompt?**
   * *Answer:* The dynamic, specific query entered by the user at each turn.
3. **What is Prompt Injection?**
   * *Answer:* When user inputs contain instructions designed to override or ignore the system prompt guidelines.

### Interview Questions
1. **What is the "Lost in the Middle" phenomenon?**
   * *Answer:* The tendency of LLMs to drop or forget details buried in the middle of long prompts. The beginning and end of prompts carry the strongest attention weights.
2. **Why use XML tags (like `<data>...</data>`) instead of plain text separators?**
   * *Answer:* XML tags are rare in normal user dialog, creating clear operational boundaries that prevent the model from parsing user payload data as execution instructions.

---

## 🐍 Module 3: Python Fundamentals & REST APIs

### Quiz
1. **What is the difference between mutable and immutable collections?**
   * *Answer:* Mutable collections (like Lists, Dictionaries, and Sets) can be edited in place. Immutable collections (like Tuples) are read-only once instantiated.
2. **Why implement jitter in backoff retry loops?**
   * *Answer:* To spread out request retries randomly, preventing a synchronized swarm of client instances from hammering a recovered server simultaneously (thundering herd problem).
