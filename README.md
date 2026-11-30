# PyQuest

A browser game for revising Data Science & AI: an in-depth **Learn** tutorial (W3Schools-style chapters with diagrams, runnable examples and quick checks), **38 coding challenges + 60 exam-style MCQs** across six modules, a timed mock exam, a scratch pad, and progress that syncs across your devices.

**Learn mode, so far:** Module 1 · Python Foundations has 17 chapters, 89 runnable examples, 45 quick checks and 19 diagrams, covering getting started, variables and types, numbers and operators, strings, conditions, loops, lists, tuples and sets, dictionaries, functions, iterators and generators, modules and pip, errors, OOP, files/CSV/JSON, Pydantic and APIs. Modules 2–6 are listed in the app and are being written next.

| Module | Region | Coding levels | Quiz |
|---|---|---|---|
| 1 · Python Foundations | Python Basics | functions, loops, dicts, comprehensions, JSON & errors, classes | 10 MCQs |
| 2 · Data Analysis | NumPy, pandas | arrays, masks, broadcasting, least squares; filter, assign, groupby, missing values, merge, pivot | 10 MCQs |
| 3 · SQL | SQL (real SQLite) | SELECT/WHERE, GROUP BY/HAVING, LEFT JOIN, CTEs, window functions | 10 MCQs |
| 4 · Statistics | Statistics | sample stats, IQR outliers, Pearson r, confidence intervals, A/B z-test | 10 MCQs |
| 5 · Applied ML | Machine Learning | splits, regression, classification, metrics, pipelines + CV | 10 MCQs |
| 6 · Gen AI | Gen AI | tokenizer, softmax/temperature, embeddings, bigram LM, RAG retriever, attention | 10 MCQs |

Every level has a full lesson, a runnable example and "watch out" tips. Your code runs as real Python in the browser through [Pyodide](https://pyodide.org) (NumPy, pandas, scikit-learn and SQLite included), so there's no server to run.

---

## Publish it on GitHub Pages (about 5 minutes)

1. Sign in at [github.com](https://github.com) and click **New repository**. Name it, e.g. `pyquest`, and choose **Public**. (GitHub Pages on a free account needs a public repository. Your progress is stored separately in a *private* gist, so nothing personal ends up in the repo.)
2. On the new repository's page, click **uploading an existing file**. Drag in `index.html`, `README.md`, `pyquest_server.py` and `.nojekyll`, then click **Commit changes**.
   *(On a phone, use "Add file → Upload files". The `.nojekyll` file is optional.)*
3. Open **Settings → Pages**. Under *Build and deployment*, set **Source: Deploy from a branch**, **Branch: main**, folder **/ (root)**, and click **Save**.
4. Wait a minute or two. Your game will be live at
   `https://<your-username>.github.io/pyquest/`
   Bookmark it, or use "Add to Home screen" on your phone.

To update the game later, upload the new `index.html` to the same repository. Progress isn't affected, because it lives in your browser and your gist.

> **Why not Google Drive?** Drive stopped serving web pages in 2016. An HTML file opened from Drive shows its source code instead of running. You can still keep a backup copy of this folder there.

---

## Sync progress across devices

Sync uses a **private GitHub Gist** (a tiny private file in your GitHub account) as the shared save file.

1. On GitHub: **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
2. Give it a name and an expiry. Under **Account permissions**, set **Gists → Read and write**. Leave everything else as it is, then generate the token and copy it.
   *(A classic token with only the `gist` scope works too.)*
3. Open PyQuest, scroll to **Sync across devices (GitHub)** at the bottom of the map, paste the token and tap **Connect**. PyQuest finds its save gist, or creates it the first time.
4. On every other phone or laptop, open the same URL and connect with the same token.

What syncs: cleared levels and XP, quiz best scores, mock exam history, your code drafts and the scratch pad. It syncs a few seconds after each change, when you return to the tab, and when you leave.

How conflicts are handled: progress only ever moves forward (best XP and best quiz score win, and the newest code draft wins), so two devices never overwrite each other's progress. **Reset progress** resets every synced device.

Safety: the token is kept only in that browser's local storage and is sent only to `api.github.com`. It can only read and write gists. To revoke access, delete the token on GitHub.

No GitHub? **Export progress** and **Import progress** on the map do the same job by hand, using a copy-and-paste code.

---

## Optional: run with your own Python (Termux / homelab)

The page normally downloads Python into the browser (about 12 MB, cached afterwards). To use the Python already on a machine instead:

```bash
# Termux example
pkg install python python-numpy
pip install pandas scikit-learn          # or use tur-repo's prebuilt packages
python pyquest_server.py                 # keep index.html in the same folder
# open http://127.0.0.1:8765
```

`python pyquest_server.py --lan` lets other devices on your Wi-Fi use it. That means they run code on this machine, so only do it on a network you trust. Sync still works from this address too.

---

## Files

| File | What it is |
|---|---|
| `index.html` | The whole game: one self-contained page |
| `pyquest_server.py` | Optional local server that runs code with your own Python |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |
| `README.md` | This guide |
