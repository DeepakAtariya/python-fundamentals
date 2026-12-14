# LLM Tutorial in Python — Learn Large Language Models Step by Step

**Learn LLMs with Python, from the ground up:** tokens, embeddings, semantic search, chat completion APIs, streaming, multi-provider wrappers, structured outputs, and prompt engineering — with small, runnable code examples and plain-English notes.

> 📅 **Updated daily.** I'm learning LLM engineering in public and push what I learn every day. ⭐ Star or 👀 watch the repo to follow along as new lessons land.

---

## Who this is for

- Python developers who want to **start building with LLMs** (ChatGPT-style apps, RAG, AI agents).
- Beginners who want to understand **how LLMs work under the hood** — not just call an API.
- Anyone preparing for **AI / LLM engineer** roles.

You only need basic Python. Every lesson is a short script you can run and modify.

---

## 📚 Learning path

### Part 1 — LLM Foundations (`llm/foundation/`)

| # | Topic | What you'll learn | Files |
|---|-------|-------------------|-------|
| 1 | **Tokens & tokenization** | What a token is, counting tokens with `tiktoken`, context windows, cost estimation, the *Lost in the Middle* paper | [`1-token`](llm/foundation/1-token) |
| 2 | **Embeddings** | Text → vectors, cosine similarity, similarity ranking, clustering similar text, building a mini semantic search | [`2-embeddings`](llm/foundation/2-embeddings) |
| 3 | **Chat Completion API** | Plain chat CLI, streaming responses, token usage & pricing, a **provider-agnostic wrapper** (Groq, Ollama, OpenAI-compatible) | [`3-chat_completion_api`](llm/foundation/3-chat_completion_api) |
| 4 | **Structured outputs & prompt engineering** | Getting reliable JSON from LLMs, prompt basics, few-shot prompting, reasoning prompts, prompt iteration | [`4-structured_format`](llm/foundation/4-structured_format) |

🚧 **Coming next:** RAG (retrieval-augmented generation), vector databases, function / tool calling, AI agents, evaluation, and fine-tuning basics.

### Part 2 — Python essentials for LLM engineers (`core_python/`)

The Python features you'll keep meeting in LLM codebases: advanced OOP, decorators, generators & iterators, context managers, and the `collections` module.

### Part 3 — DSA warm-ups (`dsa/`)

Interview-style problems (Two Sum, Group Anagrams, Top K Frequent Elements, Valid Parentheses, Product of Array Except Self) to keep problem-solving sharp.

---

## ⚙️ Setup

```bash
git clone https://github.com/DeepakAtariya/llm-tutorial-python.git
cd llm-tutorial-python

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the project root with your API keys (it's git-ignored — never commit keys):

```env
GROQ_API_KEY=your_groq_key        # free tier at https://console.groq.com
GROQ_MODEL=llama-3.1-8b-instant
PROVIDER=groq                     # or: ollama (runs locally, no key needed)
OLLAMA_MODEL=llama3.1
```

Run any lesson directly, for example:

```bash
python llm/foundation/1-token/token.py
python llm/foundation/3-chat_completion_api/streaming_chat_completion.py
```

---

## 🛠️ Tech used

Python · OpenAI SDK · Anthropic SDK · Groq · Ollama · tiktoken · sentence-transformers · scikit-learn · NumPy

---

## 🤝 Contributing

Found a bug, a clearer explanation, or a topic you'd like covered? Open an issue or a pull request — beginners welcome.

## 📄 License

[MIT](LICENSE) © Deepak Atariya
