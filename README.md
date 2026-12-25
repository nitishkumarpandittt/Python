# Python

A structured practice repository covering Python fundamentals, Data Structures & Algorithms, FastAPI basics, and introductory AI engineering concepts.

## Contents

### Data Structures & Algorithms

- **Linear (`Data Structures and Algorithms/Linear (easy)/`)**
  - *Data Structures:* Arrays & Strings (`array_module.py`, `numpy_array.py`, `strings.py`), Linked Lists (`singlyLL.py`, `doublyLL.py`, `circularLL.py`), Stacks & Queues (`stack.py`, `queue.py`, `circularQueue.py`, `deque.py`)
  - *Algorithms:* Hashing, Recursion, Searching (`LinearSearch.py`, `BinarySearch.py`), Sorting (`BubbleSort.py`, `SelectionSort.py`, `InsertionSort.py`, `MergeSort.py`, `QuickSort.py`)
- **Non-Linear (`Data Structures and Algorithms/Non-Linear (diff)/`)**
  - *Data Structures:* Trees & BST (`Trees.py`, `BSTs.py`), Heaps (`Heaps.py`), Tries (`Tries.py`), Graphs (`graphs.py`)
  - *Algorithms:* Minimum Spanning Tree, Shortest Path Algorithms, Topological Sorting

### FastAPI (`fastAPI/`)

- `main.py` — Basic FastAPI server entry point
- `crud.py` — CRUD endpoint examples

### AI Engineering (`AI engineering/Practice/`)

- `tokenization.py` — Text tokenization practice
- `selfImplementedToken.py` — Custom tokenizer implementation
- `embeddings.py` — Working with vector embeddings

### Syntax & OOP Practice (`Syntax Practice/`)

- Core concepts: `main.py`, `oops.py`, `4pillars.py`, `fileHandling.py`, `memorymngmt.py`
- **Bank Management** (`Syntax Practice/Bank Management/`): Mini project with CLI (`main.py`, `bank.py`), JSON persistence (`data.json`), and a Streamlit interface (`app.py`)

## Running Locally

```bash
git clone https://github.com/nitishkumarpandittt/Python.git
cd Python
```

Run any standalone script with Python 3.10+:

```bash
python "Data Structures and Algorithms/Linear (easy)/02. Algorithms/Searching/02. BinarySearch.py"
```

Run the FastAPI practice app (requires `fastapi` and `uvicorn`):

```bash
cd fastAPI
uvicorn main:app --reload
```

Run the Streamlit Bank Management UI (requires `streamlit`):

```bash
cd "Syntax Practice/Bank Management"
streamlit run app.py
```
