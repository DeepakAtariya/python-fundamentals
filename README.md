# Python Fundamentals: Learn Core Python & DSA Step by Step

**Core Python concepts and data-structures & algorithms problems, one runnable file per topic.** Written while learning, so each file is small, commented, and easy to experiment with.

> 📅 **Learning in public, updated regularly.** ⭐ Star or 👀 watch the repo to follow along.
>
> Learning LLMs? That lives in its own repo: **[learn-llm-with-atariya](https://github.com/DeepakAtariya/learn-llm-with-atariya)**.

---

## 🐍 Core Python (`core_python/`)

| Topic | File | What you'll learn |
|-------|------|-------------------|
| **Fundamentals** | [`python_fundamentals.py`](core_python/python_fundamentals.py) | Scope, variables, functions, the basics that everything else builds on |
| **Advanced OOP** | [`advanced_oops.py`](core_python/advanced_oops.py) | Classes, inheritance, dunder methods, dataclasses |
| **Decorators** | [`decorator.py`](core_python/decorator.py) | Functions that wrap functions, `functools.wraps`, decorators with arguments |
| **Generators & iterators** | [`generators_and_terators.py`](core_python/generators_and_terators.py) | `yield`, lazy evaluation, the iterator protocol |
| **Context managers** | [`context_managers.py`](core_python/context_managers.py) | `with`, `__enter__` / `__exit__`, `contextlib` |
| **Collections module** | [`collections_modules.py`](core_python/collections_modules.py) | `Counter`, `defaultdict`, `deque`, `namedtuple` |

## 🧩 Data Structures & Algorithms (`dsa/`)

| Problem | File | Pattern |
|---------|------|---------|
| Two Sum | [`two_sum.py`](dsa/two_sum.py) | Hash map |
| Valid Anagram | [`anagram.py`](dsa/anagram.py) | Counting |
| Group Anagrams | [`group_anagram.py`](dsa/group_anagram.py) | Hash map of sorted keys |
| Top K Frequent Elements (LeetCode 347) | [`347_top_k_elements.py`](dsa/347_top_k_elements.py) | Bucket sort / heap |
| Product of Array Except Self | [`self_product.py`](dsa/self_product.py) | Prefix & suffix products |
| Valid Parentheses | [`valid_paranthese.py`](dsa/valid_paranthese.py) | Stack |

---

## ⚙️ Run it

Python 3.10+ and nothing else: everything uses the standard library.

```bash
git clone https://github.com/DeepakAtariya/python-fundamentals.git
cd python-fundamentals

python core_python/decorator.py
python dsa/two_sum.py
```

The code is type-checked with Pyright in strict mode (see [`pyrightconfig.json`](pyrightconfig.json)).

## 🤝 Contributing

Spotted a bug or a clearer way to explain something? Open an issue or a pull request; beginners welcome.

## 📄 License

[MIT](LICENSE) © Deepak Atariya
