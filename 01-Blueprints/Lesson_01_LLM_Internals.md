# Lesson 1: How Large Language Models Work Internally

Welcome to **Lesson 1** of your journey to becoming a professional AI Agent Engineer. To design, build, and optimize robust AI agents, you must master the fundamental engineering concepts of the engine itself: the **Large Language Model (LLM)**. 

This lesson moves systematically from absolute beginner concepts to advanced, FAANG-level engineering math, detailing the Transformer architecture, Tokenization, Embeddings, Self-Attention, and the Generation Loop.

---

## 1. Concept
An **LLM** is an autoregressive mathematical function based on the **Transformer architecture**. It processes an input text (the prompt) and generates subsequent text, one token at a time, by computing probability distributions over a set vocabulary.

To understand LLM internals from beginner to advanced:
* **Beginner View:** It is a highly advanced autocomplete system that predicts the next logical text fragment based on context.
* **Intermediate View:** It maps text fragments (tokens) to multi-dimensional coordinate vectors (embeddings) and utilizes a model block to compute semantic correlations.
* **Advanced View:** It calculates dynamic relevance matrices using **Self-Attention** (via Query, Key, and Value projections), passing the outcomes through feed-forward layers and normalizations, before sampling the next token using probability functions (Temperature, Top-P, Top-K).

---

## 2. Why It Exists
Before the Transformer architecture (introduced by Google in 2017), sequence tasks relied on **Recurrent Neural Networks (RNNs)** and **Long Short-Term Memory (LSTM)** networks. These models had major flaws that prevented them from scaling:
1. **Sequential Bottleneck:** RNNs processed words one by one. To read the 100th word, the model had to pass through the first 99 sequentially. This prevented parallel training on GPUs.
2. **Gradient Vanishing/Exploding:** Over long sequences, math values during training either shrank to zero or expanded to infinity, preventing models from learning long associations.
3. **Context Amnesia:** RNNs struggled to maintain associations over long passages. The beginning of a paragraph was often forgotten by the end.

The **Transformer** resolved these scaling limitations. By processing all input tokens in parallel and calculating relative attention scores, it allowed:
* Perfect parallel processing on GPUs (slashing training times).
* Persistent context lookup across long sequences using a mathematical attention pathway.

---

## 3. Real World Example
When you ask ChatGPT or Claude to write code:
1. Your raw text is tokenized into IDs (e.g., `"def"` becomes `452`).
2. The system embeds these IDs into vectors.
3. The attention mechanism cross-references your prompt instructions against the database schema or code block you provided.
4. The model outputs a probability list. If you set `temperature = 0.0`, the system deterministically picks the highest-scoring token to write logical code.

---

## 4. Visual Diagram
Below is the structural flow of text through the tokenization pipeline and the internal components of a Transformer Decoder layer.

### 4.1. Tokenization to Embedding Pipeline
```
Raw Input Text:   "The cat sat"
                        │
                        ▼ (Tokenizer splits text into chunks)
Sub-word Tokens:  ["The", " cat", " sat"]
                        │
                        ▼ (Tokenizer maps text chunks to vocabulary IDs)
Vocabulary IDs:   [12, 532, 2901]
                        │
                        ▼ (Embedding Table maps IDs to coordinate vectors)
Embeddings (Dim d): [[ 0.12, -0.45, ... ], [ 0.88, 0.01, ... ], [ -0.21, 0.95, ... ]]
```

### 4.2. Decoder Architecture Overview
```
                   Input Embeddings + Positional Encoding
                                  │
                                  ▼
                   ┌─────────────────────────────┐
                   │   Layer Normalization       │
                   └──────────────┬──────────────┘
                                  ├──────────────────────────────┐
                                  ▼                              │ (Residual Connection)
                   ┌─────────────────────────────┐               │
                   │    Multi-Head Attention     │               │
                   │  (Computes Q, K, V Matrix)  │               │
                   └──────────────┬──────────────┘               │
                                  ▼                              │
                                  + ◄────────────────────────────┘
                                  │
                                  ▼
                   ┌─────────────────────────────┐
                   │   Layer Normalization       │
                   └──────────────┬──────────────┘
                                  ├──────────────────────────────┐
                                  ▼                              │ (Residual Connection)
                   ┌─────────────────────────────┐               │
                   │    Feed-Forward Network     │               │
                   └──────────────┬──────────────┘               │
                                  ▼                              │
                                  + ◄────────────────────────────┘
                                  │
                                  ▼
                          Linear Projection
                                  │
                                  ▼
                           Softmax Layer
                                  │
                                  ▼
                        Next Token Probabilities
```

---

## 5. Code Example
Here is a production-quality, PEP 8-compliant Python simulation showing how tokenization, embeddings, self-attention, and sampling work together.

> [!NOTE]
> This code is located in the workspace at [Project-GOGA/Projects/llm_simulator/main.py](file:///d:/AI-Agent-Mastery/Project-GOGA/Projects/llm_simulator/main.py).

```python
import math
import random
from typing import List, Dict, Tuple

class SimpleTokenizer:
    """
    A basic character-based/subword-style tokenizer for educational simulation.
    Maps string tokens to integer IDs and vice versa.
    """
    def __init__(self) -> None:
        self.vocab: List[str] = [
            "<PAD>", "<UNK>", "The", "cat", "sat", "on", "mat", "dog", "ran", 
            "chased", "mouse", "under", "table", "chair", "blue", "sky", "is", "bright"
        ]
        self.token_to_id: Dict[str, int] = {token: idx for idx, token in enumerate(self.vocab)}
        self.id_to_token: Dict[int, str] = {idx: token for idx, token in enumerate(self.vocab)}

    def encode(self, text: str) -> List[int]:
        """Converts raw text into a list of token IDs."""
        tokens = text.split()
        encoded_ids = []
        for token in tokens:
            if token in self.token_to_id:
                encoded_ids.append(self.token_to_id[token])
            else:
                encoded_ids.append(self.token_to_id["<UNK>"])
        return encoded_ids

    def decode(self, token_ids: List[int]) -> str:
        """Converts token IDs back into readable text."""
        tokens = [self.id_to_token.get(idx, "<UNK>") for idx in token_ids]
        return " ".join(tokens)


class EmbeddingEngine:
    """
    Simulates token embeddings where each token ID maps to a low-dimensional semantic vector.
    """
    def __init__(self, vocab_size: int, embedding_dim: int) -> None:
        self.vocab_size = vocab_size
        self.embedding_dim = embedding_dim
        # Initialize pseudorandom semantic vectors for each vocabulary item
        random.seed(42)
        self.embedding_table: List[List[float]] = [
            [random.uniform(-1.0, 1.0) for _ in range(embedding_dim)]
            for _ in range(vocab_size)
        ]

    def get_embeddings(self, token_ids: List[int]) -> List[List[float]]:
        """Retrieves semantic vectors for a sequence of token IDs."""
        return [self.embedding_table[idx] for idx in token_ids]


class SelfAttentionBlock:
    """
    Simulates a Single-Head Scaled Dot-Product Attention mechanism.
    Formula: softmax(Q * K^T / sqrt(d_k)) * V
    """
    def __init__(self, d_k: int) -> None:
        self.d_k = d_k

    def _dot_product(self, vec_a: List[float], vec_b: List[float]) -> float:
        """Calculates scalar product of two vectors."""
        return sum(a * b for a, b in zip(vec_a, vec_b))

    def _softmax(self, scores: List[float]) -> List[float]:
        """Applies softmax activation function to normalize scores into probabilities."""
        max_score = max(scores)  # Stabilize mathematically
        exp_scores = [math.exp(s - max_score) for s in scores]
        sum_exp = sum(exp_scores)
        return [e / sum_exp for e in exp_scores]

    def forward(self, queries: List[List[float]], keys: List[List[float]], values: List[List[float]]) -> Tuple[List[List[float]], List[List[float]]]:
        """
        Computes attention output vectors and attention weight matrices.
        """
        num_queries = len(queries)
        num_keys = len(keys)
        
        # Calculate raw dot product scores: Q * K^T
        attention_weights = []
        for q_idx in range(num_queries):
            query_vector = queries[q_idx]
            scores = []
            for k_idx in range(num_keys):
                key_vector = keys[k_idx]
                # Scale dot product score by dividing by sqrt(d_k)
                score = self._dot_product(query_vector, key_vector) / math.sqrt(self.d_k)
                scores.append(score)
            
            # Normalize with softmax
            probabilities = self._softmax(scores)
            attention_weights.append(probabilities)

        # Compute output as weighted sum of Value vectors: weights * V
        outputs = []
        for q_idx in range(num_queries):
            weights = attention_weights[q_idx]
            output_vector = [0.0] * len(values[0])
            for k_idx in range(num_keys):
                weight = weights[k_idx]
                val_vector = values[k_idx]
                for dim in range(len(val_vector)):
                    output_vector[dim] += weight * val_vector[dim]
            outputs.append(output_vector)

        return outputs, attention_weights


class AutoregressiveGenerator:
    """
    Simulates the generation loop of an autoregressive model.
    """
    def __init__(self, tokenizer: SimpleTokenizer, embedding_engine: EmbeddingEngine, attention: SelfAttentionBlock) -> None:
        self.tokenizer = tokenizer
        self.embedding_engine = embedding_engine
        self.attention = attention

    def select_next_token(self, logits: List[float], temperature: float) -> int:
        """
        Samples next token using temperature parameters.
        Low temperature: highly deterministic.
        High temperature: random/creative.
        """
        if temperature <= 0.0:
            return logits.index(max(logits))
            
        # Scale logits by temperature
        scaled_logits = [l / temperature for l in logits]
        max_logit = max(scaled_logits)
        exp_logits = [math.exp(l - max_logit) for l in scaled_logits]
        sum_exp = sum(exp_logits)
        probs = [e / sum_exp for e in exp_logits]
        
        # Sample token index based on probability distribution
        return random.choices(range(len(probs)), weights=probs, k=1)[0]

    def generate(self, prompt: str, max_tokens: int, temperature: float) -> str:
        """
        Executes the autoregressive token generation loop.
        """
        print(f"Initial Prompt: '{prompt}'")
        token_ids = self.tokenizer.encode(prompt)
        
        for _ in range(max_tokens):
            embeddings = self.embedding_engine.get_embeddings(token_ids)
            outputs, weights = self.attention.forward(embeddings, embeddings, embeddings)
            
            # Simple simulation: dot product output vector against vocabulary embeddings
            last_output_vector = outputs[-1]
            simulated_logits = []
            
            for vocab_idx in range(len(self.tokenizer.vocab)):
                vocab_vector = self.embedding_engine.embedding_table[vocab_idx]
                logit = sum(o * v for o, v in zip(last_output_vector, vocab_vector))
                simulated_logits.append(logit)
            
            next_token_id = self.select_next_token(simulated_logits, temperature)
            
            # Prevent endless unknown/pad outputs in demo
            if next_token_id in [0, 1]:
                next_token_id = random.choice([2, 3, 4, 5, 6, 7])
                
            token_ids.append(next_token_id)
            print(f"Generated: {self.tokenizer.id_to_token[next_token_id]} | Active context: {self.tokenizer.decode(token_ids)}")
            
        return self.tokenizer.decode(token_ids)
```

---

## 6. Step-by-Step Explanation
1. **`SimpleTokenizer`:** Standardizes text parsing. The `encode` method splits words on spacing and resolves them to numerical dictionary index mappings.
2. **`EmbeddingEngine`:** Initialized with a random float table matrix representing coordinates. When queried, it translates vocabulary indices to lists of floats representing semantic values.
3. **`SelfAttentionBlock`:** Executes attention math.
   * `_dot_product`: Multiplies element-wise corresponding vector arrays to establish overlap.
   * `forward`: Compares query coordinates against key coordinates. Divides by `sqrt(d_k)` to scale scores (preventing softmax gradients from vanishing), normalizes scores using softmax, and applies those weight scores to calculate outputs from value arrays.
4. **`AutoregressiveGenerator.generate`:** The main engine loop. It encodes the string prompt, grabs embeddings, feeds queries/keys/values to attention, estimates output projections against potential tokens, and samples the next index before repeating.

---

## 7. Best Practices
* **Use Low Temperatures (e.g. 0.0 - 0.2) for Structure:** Use low temperatures for deterministic tasks like writing JSON, executing code, or performing math calculations.
* **Use High Temperatures (e.g. 0.7 - 1.0) for Synthesis:** Use higher values for translation variants, creative copywriting, or brainstorming applications.
* **Monitor Token Thresholds Proactively:** Always check input sizes before invoking remote APIs. This avoids costly context overflows or mid-generation drops.
* **Avoid Combining Extreme Temperature & Top-P Values:** Adjust either temperature or Top-P. Adjusting both simultaneously degrades the syntactic structure of responses.

---

## 8. Industry Secret
In production environments, computing self-attention over long prompts represents a massive latency and compute cost. 

To scale, enterprise systems use:
* **Grouped-Query Attention (GQA):** Instead of assigning unique key/value heads for every query head, multiple query heads share a single key/value head. This slashes the memory footprint of weights and speeds up inference by up to 2-3x.
* **Speculative Decoding:** A small, lightweight "draft" model guesses the next 5 tokens quickly. A large, expensive "verifier" model evaluates those 5 tokens in parallel in a single computational pass. If correct, generation speeds up dramatically.

---

## 9. Common Mistakes
* **Assuming the LLM searches the web by default:** Standard LLMs only predict the next word based on trained static weights. Without search tools, they cannot retrieve real-time facts.
* **Mixing up Character vs. Token limits:** Developers often write code checking `len(prompt_string)` expecting it to equal tokens. Since 1 token $\approx$ 4 characters, this logic leads to bad capacity errors.
* **Neglecting System Instruction placement:** Placing instructions in the middle of long data arrays rather than the end, leading to "Lost in the Middle" attention issues.

---

## 10. Interview Questions
1. **Explain the purpose of dividing the dot product by $\sqrt{d_k}$ in self-attention.**
   * *Answer:* For large dimension sizes ($d_k$), the dot products grow large in magnitude. This pushes the softmax function into regions with extremely small gradients (vanishing gradients). Scaling by $\sqrt{d_k}$ stabilizes the numbers and keeps gradients active.
2. **What is the difference between Autoregressive Generation and parallel processing during training?**
   * *Answer:* During training, the target sequence is fully known. We feed the entire text to the model and use a "causal mask" to prevent tokens from looking ahead. This allows us to calculate loss for all tokens in parallel. During inference, the next token is unknown, so we must calculate tokens sequentially in an autoregressive loop.
3. **What is KV Caching and why is it used?**
   * *Answer:* In autoregressive generation, keys and values of previous tokens do not change. To avoid recalculating key and value vectors for all historical tokens at every single generation step, we store them in a buffer (KV Cache). This reduces the next-token attention complexity from $O(N^2)$ to $O(N)$.

---

## 11. Mini Project
Modify the generator code in [main.py](file:///d:/AI-Agent-Mastery/Project-GOGA/Projects/llm_simulator/main.py) to implement a **Top-K Filter** inside the `select_next_token` function. 
* This should sort the simulated logits and select only from the top $K$ values before applying the temperature calculation, protecting the generator from picking completely illogical tokens.

---

## 12. Homework
* **Task 1:** Write a Python function that uses a simple tokenizer estimation to verify if a prompt fits within a strict 100-token capacity before making simulated API requests.
* **Task 2:** Diagram the matrix multiplication step of the scaled dot product attention mechanism on paper or using ASCII to illustrate how $Q$, $K^T$, and $V$ interact.

---

## 13. Cheat Sheet
* **Temperature Range:**
  * `0.0`: Deterministic. Picks highest probability.
  * `0.2 - 0.5`: Focused, high coherence.
  * `0.7 - 0.9`: Creative, balanced.
  * `1.0+`: Random, risk of syntax breakdown.
* **Token Approximations:**
  * 1 word $\approx$ 1.33 tokens.
  * 1 token $\approx$ 4 characters.
  * 100 tokens $\approx$ 75 words.

---

## 14. Notes
* Models require substantial GPU memory (VRAM). A 7B parameter model in FP16 precision requires $7 \times 2 = 14 \text{ GB}$ of VRAM just to load weights. By using quantization (e.g. INT4 precision), this footprint shrinks to $7 \times 0.5 = 3.5 \text{ GB}$ of VRAM, allowing the model to run on consumer-grade hardware.

---

## 15. Revision Summary
* LLMs generate text by predicting the next token one-by-one in an autoregressive loop.
* The Transformer architecture uses self-attention to process entire text passages in parallel, bypassing the limits of old sequential RNNs.
* Attention uses Query, Key, and Value projections to calculate relative token importance.
* Sampling parameters like temperature control the randomness of token choices during generation.

---

### 📂 Lesson Meta-Information
* **Estimated Learning Time:** 90 Minutes.
* **Next Lesson Preview:** *Lesson 2: REST APIs & Structuring Model Payloads (OpenAI, Gemini, Anthropic)*.

```
AI-Agent-Mastery/
│
├── Project-GOGA/
│   ├── Lessons/
│   │   ├── Lesson_01_LLM_Internals.md
│   │   └── Lesson_06_Tool_Calling.md
│   │
│   └── Projects/
│       └── llm_simulator/
│           └── main.py
```

* **Git Commit Message:**
```text
feat(lessons): rewrite Lesson 1 to follow FAANG bootcamp structure and add llm_simulator main script
```
