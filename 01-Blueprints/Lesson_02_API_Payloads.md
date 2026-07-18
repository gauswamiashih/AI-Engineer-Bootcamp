# Lesson 2: REST APIs & Structuring Model Payloads (OpenAI, Gemini, Anthropic)

Welcome to **Lesson 2** of your journey to becoming a professional AI Agent Engineer. 

To build autonomous agents that interact with external services, you must master how LLM providers communicate over the web. This lesson details the core protocols of **REST APIs**, explains how to structure message payloads across major AI providers (OpenAI, Gemini, and Anthropic), and teaches how to handle API interactions safely and efficiently at a FAANG scale.

---

## 1. Concept
An **API (Application Programming Interface)** is the standard channel through which different software applications talk to each other. Most modern web-based AI APIs use **REST (Representational State Transfer)**, communicating over the **HTTP** protocol using standardized JSON payloads.

When building AI applications, you do not just send a raw string to an LLM. Instead, you send a structured **JSON Array of Message Objects**, where each object represents a turn in the conversation with a designated `role` and `content`.

---

## 2. Why It Exists
LLM servers are stateless. They do not maintain active session memory between API requests. To continue a conversation, you must re-transmit the entire conversation history (the context) with every new request.

Using a standardized list of message objects with defined roles (`system`, `user`, `assistant`) allows:
1. **Context Segmentation:** The LLM knows exactly which instructions are rules (system), which are user queries (user), and which are past model responses (assistant).
2. **Deterministic Processing:** API servers can parse, count, and validate tokens in the historical buffer efficiently.
3. **Structured Integration:** Developers can programmatically append system prompts, few-shot examples, and tools into a single JSON body.

---

## 3. Real World Example
Imagine a customer service chatbot. The backend server maintains a conversation list in memory. When the user types `"Where is my order?"`, the backend packages the system instructions, the chat history, and the new query into a payload, sends it to the OpenAI endpoint, parses the returned JSON, and displays the response to the user.

---

## 4. Visual Diagram

### 4.1. Client-to-API Interaction Flow
```
┌───────────────┐                  POST /v1/chat/completions                  ┌─────────────┐
│               │ ──────────────────────────────────────────────────────────► │             │
│  Client App   │                   (Headers + JSON Payload)                  │   LLM API   │
│   (Backend)   │ ◄────────────────────────────────────────────────────────── │  Provider   │
│               │             Response Code: 200 OK (JSON Body)               │  (Servers)  │
└───────────────┘                                                             └─────────────┘
```

### 4.2. Comparative Message Layouts
```
OpenAI Payload:
[
  {"role": "system", "content": "You are a helpful assistant."},
  {"role": "user", "content": "Hello!"}
]

Anthropic Payload:
* System prompt is sent as a top-level parameter, NOT in the messages array:
{
  "system": "You are a helpful assistant.",
  "messages": [
    {"role": "user", "content": "Hello!"}
  ]
}

Gemini Payload (Uses 'contents' and 'parts'):
{
  "contents": [
    {
      "role": "user",
      "parts": [{"text": "Hello!"}]
    }
  ]
}
```

---

## 5. Code Example
Here is a production-quality, PEP 8-compliant Python script that structures payloads and handles HTTP calls to model providers using standard library utilities and client wrappers.

> [!NOTE]
> This code is located in your workspace at [Project-GOGA/Projects/api_router/main.py](file:///d:/AI-Agent-Mastery/Project-GOGA/Projects/api_router/main.py).

```python
import os
import time
import json
import logging
from typing import List, Dict, Any, Optional

# Setup logger
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger("APIRouter")


class APIClientRouter:
    """
    Simulates a production-grade multi-provider API router that handles 
    payload translation, timeouts, and fallback routing logic.
    """
    def __init__(self) -> None:
        # Load API credentials securely from environment
        self.openai_key = os.getenv("OPENAI_API_KEY", "mock_openai_key_1234")
        self.gemini_key = os.getenv("GEMINI_API_KEY", "mock_gemini_key_1234")
        self.anthropic_key = os.getenv("ANTHROPIC_API_KEY", "mock_anthropic_key_1234")

    def format_openai_payload(self, system_prompt: str, user_message: str) -> Dict[str, Any]:
        """Structures payload according to OpenAI chat completion specifications."""
        return {
            "model": "gpt-4o",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.2
        }

    def format_anthropic_payload(self, system_prompt: str, user_message: str) -> Dict[str, Any]:
        """Structures payload according to Anthropic messages API specifications."""
        return {
            "model": "claude-3-5-sonnet",
            "system": system_prompt,  # Placed as top-level property
            "messages": [
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 1024,
            "temperature": 0.2
        }

    def format_gemini_payload(self, system_prompt: str, user_message: str) -> Dict[str, Any]:
        """Structures payload according to Google Gemini API specifications."""
        return {
            "contents": [
                {
                    "role": "user",
                    "parts": [{"text": f"Instructions: {system_prompt}\nQuery: {user_message}"}]
                }
            ],
            "generationConfig": {
                "temperature": 0.2
            }
        }

    def send_mock_request(self, provider: str, payload: Dict[str, Any], simulate_error: bool = False) -> Dict[str, Any]:
        """
        Simulates sending an HTTP POST request to the provider endpoint with timeouts
        and robust error handling.
        """
        logger.info(f"Sending payload to {provider.upper()} endpoint...")
        time.sleep(1.2)  # Simulate network latency
        
        if simulate_error:
            raise ConnectionError(f"HTTP 429: Too Many Requests from {provider.upper()}")

        # Simulating standard response payload structures
        return {
            "status": "success",
            "provider_used": provider,
            "response_text": f"This is a simulated response from {provider.upper()} using model: {payload.get('model', 'default')}",
            "usage": {
                "prompt_tokens": 35,
                "completion_tokens": 20,
                "total_tokens": 55
            }
        }

    def execute_with_fallback(self, system_prompt: str, user_message: str) -> Dict[str, Any]:
        """
        Executes API call, falling back to Gemini if OpenAI rate limits or fails.
        """
        # Step 1: Format and attempt OpenAI
        openai_payload = self.format_openai_payload(system_prompt, user_message)
        try:
            # We simulate a RateLimit Error for demonstration purposes
            response = self.send_mock_request("openai", openai_payload, simulate_error=True)
            return response
        except ConnectionError as err:
            logger.warning(f"Primary provider failed: {err}. Initiating fallback to Gemini...")
            
            # Step 2: Format and call Gemini
            gemini_payload = self.format_gemini_payload(system_prompt, user_message)
            try:
                response = self.send_mock_request("gemini", gemini_payload)
                return response
            except Exception as fallback_err:
                logger.error(f"Fallback provider also failed: {fallback_err}")
                return {"status": "error", "message": str(fallback_err)}


def main() -> None:
    logger.info("Initializing API Payload Router Simulation...")
    router = APIClientRouter()
    
    system = "You are a professional code review assistant."
    user = "Review this Python code for PEP-8 compliance."
    
    # Run simulation demonstrating automatic fallback logic
    result = router.execute_with_fallback(system, user)
    print("\n" + "="*50)
    print(f"Final Router Execution Result:\n{json.dumps(result, indent=2)}")
    print("="*50 + "\n")


if __name__ == "__main__":
    main()
```

---

## 6. Step-by-Step Explanation
1. **`format_openai_payload`**: Packs the system rules and user messages into a flat `messages` list with designated roles.
2. **`format_anthropic_payload`**: Segregates the system instructions by lifting them into a top-level parameter (`"system"` key), satisfying Claude API schema constraints.
3. **`format_gemini_payload`**: Translates context inputs into the `"contents"` list containing nested `"parts"` dictionaries as required by Google.
4. **`execute_with_fallback`**: Implements basic reliability architecture. If the initial call fails (simulated using `simulate_error=True`), the block catches the exception and routes the query to the fallback provider seamlessly.

---

## 7. Best Practices
* **Enforce Call Timeouts:** Never let an API call run indefinitely. Always set request timeouts (e.g. `timeout=30.0` in Python `requests`) to prevent connection hang-ups from blocking your application.
* **Implement Exponential Backoff with Jitter:** When handling transient errors (HTTP 502/503/429), retry with increasing delays (e.g. $1\text{s}, 2\text{s}, 4\text{s}$) plus a random fractional delay (jitter) to prevent hammering the service.
* **Secure API Keys:** Never hardcode credentials in code. Load them dynamically using environment variables (`os.environ`) or secret managers (e.g. AWS Secrets Manager).

---

## 8. Industry Secret
At high-throughput scales (e.g. millions of calls per day), payload serialization and context transfer dominate network overhead. 
To optimize:
* **LLMs utilize HTTP/2 Multiplexing:** Client SDKs use persistent HTTP/2 connections to allow multiple parallel queries over a single TCP connection, slashing latency.
* **Header Optimization:** Setting compression headers (`Accept-Encoding: gzip`) reduces text data transit sizes by up to 70%.

---

## 9. Common Mistakes
* **Using Incorrect Role Labels:** Passing `"role": "bot"` or `"role": "model"` to OpenAI endpoints. Only `"system"`, `"user"`, and `"assistant"` are valid.
* **Not Handling JSON Decodes Safely:** Attempting to read `response.json()` without wrapped try-except blocks, causing app crashes when upstream APIs return raw text error pages.
* **Bleeding Variables into System Prompts:** Directly formatting raw user inputs into the system string, making the model highly vulnerable to prompt injection attacks.

---

## 10. Interview Questions
1. **What is the structural difference in system prompt placement between Anthropic's Messages API and OpenAI's Chat Completions API?**
   * *Answer:* OpenAI accepts the system prompt as an element inside the `messages` array with `"role": "system"`. Anthropic treats the system prompt as a separate top-level parameter in the payload, outside the `messages` list.
2. **Why is it important to include "Jitter" when implementing exponential backoff?**
   * *Answer:* If a server goes down, multiple instances of your application will fail simultaneously. If they all retry on a fixed exponential schedule, they will hit the server again at the exact same moment, causing a secondary outage (thundering herd problem). Jitter adds random noise to delays to spread out the request volume.
3. **How do client libraries optimize latency over multiple calls?**
   * *Answer:* They utilize connection pooling and persistent connections (HTTP Keep-Alive) to reuse existing TCP sockets rather than performing new TCP and TLS handshakes for every individual call.

---

## 11. Mini Project
Modify [main.py](file:///d:/AI-Agent-Mastery/Project-GOGA/Projects/api_router/main.py) to implement an **Exponential Backoff Loop** inside the `send_mock_request` simulation.
* Make the request retry up to 3 times, doubling the delay time between each attempt if a `ConnectionError` is raised.

---

## 12. Homework
* **Task 1:** Write a Python function that parses a standard API usage response dictionary and calculates the monetary cost of the call based on input/output pricing parameters.
* **Task 2:** Set up a local `.env` file containing fake keys and load them into a script using `python-dotenv`.

---

## 13. Cheat Sheet
* **Role Mappings:**
  * System prompt role: `system` (OpenAI), `system` param (Anthropic).
  * User message role: `user` (All).
  * Model response role: `assistant` (OpenAI/Anthropic), `model` (Gemini content object).
* **Common Response Codes:**
  * `200 OK`: Successful response.
  * `400 Bad Request`: Invalid payload parameters.
  * `401 Unauthorized`: Bad API key credentials.
  * `429 Too Many Requests`: Rate limit hit.

---

## 14. Notes
* The connection handshake (TCP/TLS) accounts for up to 30% of total response times for short prompts. Reusing connection pools (e.g. `urllib3.PoolManager` or `httpx.Client`) is the single most effective way to optimize request latencies in high-performance pipelines.

---

## 15. Revision Summary
* LLM APIs are stateless and require sending the entire chat log as a structured message array in each turn.
* Payload formats differ across providers: Anthropic requires system prompt segregation, while OpenAI accepts system roles inline.
* Failover patterns (like falling back to alternative providers) are critical to ensuring 99.9% uptime in production AI agents.

---

### 📂 Lesson Meta-Information
* **Estimated Learning Time:** 60 Minutes.
* **Next Lesson Preview:** *Lesson 3: Designing API Integrations (Building the Weather & News Portfolio Tools)*.

```
AI-Agent-Mastery/
│
├── Project-GOGA/
│   ├── Lessons/
│   │   ├── Lesson_01_LLM_Internals.md
│   │   ├── Lesson_02_API_Payloads.md
│   │   └── Lesson_06_Tool_Calling.md
│   │
│   └── Projects/
│       └── api_router/
│           └── main.py
```

* **Git Commit Message:**
```text
feat(lessons): add Lesson 2 API payloads and fallback api_router simulator project
```
