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
            # 1. Fetch word vectors
            embeddings = self.embedding_engine.get_embeddings(token_ids)
            
            # 2. Compute Self-Attention outputs
            # In a basic decoder model, queries, keys, and values are projected from the same embeddings
            outputs, weights = self.attention.forward(embeddings, embeddings, embeddings)
            
            # 3. Simulate vocabulary logits projection using the last token's attention output
            # We map the dimensions of the final vector output to vocab score probabilities
            last_output_vector = outputs[-1]
            simulated_logits = []
            
            # Simple simulation: dot product output vector against vocabulary embeddings
            for vocab_idx in range(self.tokenizer.encode("<PAD>")[0], len(self.tokenizer.vocab)):
                vocab_vector = self.embedding_engine.embedding_table[vocab_idx]
                logit = sum(o * v for o, v in zip(last_output_vector, vocab_vector))
                simulated_logits.append(logit)
            
            # Pad front index mismatch if necessary
            next_token_id = self.select_next_token(simulated_logits, temperature)
            
            # Avoid predicting padding/unknown keys continually
            if next_token_id in [0, 1]:  # PAD or UNK
                next_token_id = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
                
            token_ids.append(next_token_id)
            print(f"Generated: {self.tokenizer.id_to_token[next_token_id]} | Active context: {self.tokenizer.decode(token_ids)}")
            
        return self.tokenizer.decode(token_ids)


def main() -> None:
    print("Initializing FAANG Bootcamp LLM Internals Simulator...\n")
    tokenizer = SimpleTokenizer()
    embedding = EmbeddingEngine(vocab_size=len(tokenizer.vocab), embedding_dim=8)
    attention = SelfAttentionBlock(d_k=8)
    generator = AutoregressiveGenerator(tokenizer, embedding, attention)

    prompt = "The cat sat on"
    
    print("\n--- Running with Low Temperature (0.1) -> Predictable ---")
    generator.generate(prompt, max_tokens=4, temperature=0.1)

    print("\n--- Running with High Temperature (1.2) -> Creative/Random ---")
    generator.generate(prompt, max_tokens=4, temperature=1.2)

if __name__ == "__main__":
    main()
