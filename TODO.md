# Building this project — plain roadmap

## What this project is

You are building a **pipeline** that goes from the Enron email dump to **scores of “how unusual is each person’s communication pattern,”** using **graph structure and metadata** (who emailed whom, when, threads, CCs, etc.) — **not** by reading email bodies for the core story.

The **design rationale** (why people as nodes, rolling windows, how you’ll evaluate, what you’re *not* doing) lives in [`enron_gnn_architecture.md`](enron_gnn_architecture.md). This file is only **the order of work**, in everyday terms.

---

## Where you are today

You can **unpack the public dataset** and **count mailboxes** with stage 1 in [`run.py`](run.py). The **`src/enron_gnn/`** package already has preprocessing, graph, temporal, features, models, training, and evaluation modules. Stages 2 through 5 are **not wired into the runner yet**.

You also have a **single runner** ([`run.py`](run.py)) with flags for **“reuse what’s already built”** vs **“throw away and rebuild”** per stage — so as you add stages, you keep that pattern.

---

## What to build next (in order)

### 1. Turn raw emails into a clean timeline

**In plain terms:** Read the mail folders, pull out **dates, senders, recipients, threading hints** (what’s a reply chain), and store something you can **filter by time** and **sort**.

**Why next:** Everything after this assumes you’re not re-parsing half a million files every time.

---

### 2. Build the “who talks to whom” network

**In plain terms:** Decide **who counts as one person** when the same human has several addresses. Then draw **directed links** (A emailed B) and keep **multiple sends** as separate links where the design calls for it — not just one summarized edge.

**Why next:** The graph is the object the rest of the project is about.

---

### 3. Add behavior over time (windows)

**In plain terms:** Chop time into **rolling chunks** (the architecture picks length and step). For each chunk, attach **simple structural and behavioral numbers** to people (how connected they are, how bursty email is, reply delays, CC habits, etc.), **without** filling in fake data when someone is inactive.

**Why next:** Fraud timelines are about **change**, not a single static snapshot.

---

### 4. Train the detector (self-supervised)

**In plain terms:** Train a model that **reconstructs** the graph (or node neighborhoods). People who **don’t fit the usual pattern** get **high error** → treated as **more anomalous**. Optionally chain **across time** so drift matters.

**Why next:** This is where “unusual” becomes a single score per person per window.

---

### 5. Measure whether it’s meaningful

**In plain terms:** **Hold out** the people you already know are central to the scandal from **training**, then check if the model still **ranks them high** afterward. Use **sensible metrics** for rare positives, and **spot-check dates** around known Enron events as a sanity check — **not** as training labels.

**Why next:** Without this, you can’t tell signal from a pretty picture.

---

## After the pipeline works

**Stress-test choices:** Change one knob at a time (how you define a “relationship,” window length, which features you include, how you aggregate, how deep the network is) and see what breaks — that feeds an honest “where it fails” story.

**Optional later phase:** Add **very light** text-derived signals (e.g. length or subject complexity) only after the core pipeline is credible, and treat them as **higher-risk** for bias or leakage.

---

## If you need implementation detail

Use [`enron_gnn_architecture.md`](enron_gnn_architecture.md) for definitions and constraints. Use [`run.py`](run.py) for how “rebuild vs reuse” is expressed on the command line.
