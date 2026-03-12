# git-tutorial 🌿

A hands-on introduction to the **real** Git workflow used in every software team on the planet.

By the end of this tutorial you will know how to:
- work on a feature branch instead of `main`
- write meaningful commit messages
- open a Pull Request (PR) and get your code reviewed
- understand, create, and resolve a **merge conflict**

> **Who is this for?**
> Giulia and any EPFL friend who wants to learn Git properly — not just `git add . && git commit -m "stuff"`.

---

## Repository structure

| File | Owner | Purpose |
|------|-------|---------|
| `marco.py` | Marco | Marco's personal module — do not edit directly |
| `giulia.py` | Giulia | Giulia's personal module — do not edit directly |
| `shared.py` | Everyone | Shared utilities — where collaboration (and conflicts!) happen |

---

## Prerequisites

1. **Git installed** — check with `git --version`. If missing: https://git-scm.com/downloads
2. **A GitHub account** — https://github.com
3. **Python 3.10+** — check with `python3 --version`
4. Basic comfort with the terminal (you have this from CS121 👍)

---

## Core concept: the branch-based workflow

```
main  ────●────────────────────────────●────▶
           \                          /
feature     ●──●──●  (your work)  ──●
               branch              PR + merge
```

The golden rule: **never commit directly to `main`**.
Always: **branch → work → PR → review → merge**.

---

## Setup: clone the repo

```bash
# Clone it to your machine
git clone https://github.com/YOUR_USERNAME/git-tutorial.git
cd git-tutorial

# Confirm you are on main and everything is clean
git status
git log --oneline
```

---

## Exercise 1 — Your first Pull Request

**Goal:** add a real function to `giulia.py` following the full branch → PR workflow.

### Step 1 — Create a feature branch

A branch is an independent line of work. You name it after what you're doing.

```bash
git checkout -b feature/giulia-functions
```

Check that you are on the new branch:

```bash
git branch
# * feature/giulia-functions
#   main
```

> `git checkout -b <name>` creates the branch AND switches to it in one command.

### Step 2 — Make your change

Open `giulia.py` in your editor and **replace the `placeholder()` function** with something real. The file has ideas — pick one or invent your own.

### Step 3 — Stage and commit

```bash
# See what changed
git diff

# Stage only the file you edited (be intentional — never blindly stage everything)
git add giulia.py

# Check what is staged before committing
git status

# Commit with a descriptive message
git commit -m "Add factorial function to giulia.py"
```

**What makes a good commit message?**
- ✅ `Add factorial function to giulia.py`
- ✅ `Fix off-by-one error in running_average`
- ❌ `update`
- ❌ `fix stuff`
- ❌ `asdfgh`

The rule of thumb: finish the sentence *"If applied, this commit will…"*

### Step 4 — Push your branch to GitHub

```bash
git push origin feature/giulia-functions
```

You will see a link to create a Pull Request. Or go to GitHub → your repo → "Compare & pull request".

### Step 5 — Open a Pull Request

On GitHub:
1. Click **"Compare & pull request"**
2. Set **base:** `main` ← **compare:** `feature/giulia-functions`
3. Write a clear **title**: `Add factorial function to giulia.py`
4. Write a short **description**: what you added and why
5. Assign **Marco as reviewer**
6. Click **"Create pull request"**

### Step 6 — Review and merge

Marco will review the PR. He might:
- approve it as-is ✅
- leave a comment asking for a small change 💬

If there is a review comment, make the fix on the **same branch**:

```bash
# Edit the file, then:
git add giulia.py
git commit -m "Address review: improve docstring"
git push origin feature/giulia-functions
```

The PR updates automatically. Once approved → **"Merge pull request"** on GitHub.

### Step 7 — Clean up

After merging, bring your local `main` up to date and delete the feature branch:

```bash
git checkout main
git pull origin main
git branch -d feature/giulia-functions
```

🎉 **That is the full workflow.** Every professional team does exactly this.

---

## Exercise 2 — Merge conflicts (don't panic!)

A merge conflict happens when two people edit the **same lines** of the same file on different branches. Git cannot guess which version to keep — so it asks you.

We will create one on purpose so it is not scary when it happens for real.

### The scenario

Both Marco and Giulia will independently add a new function to `shared.py` at the **same location** in the file, on separate branches.

### Step 1 — Giulia creates her branch and adds a function

```bash
git checkout main
git pull origin main          # always start from an up-to-date main
git checkout -b feature/add-square-function
```

At the bottom of `shared.py`, **before** the `if __name__ == "__main__":` block, add:

```python
def square(n: float) -> float:
    """Return the square of n."""
    return n * n
```

Also add your name to `CONTRIBUTORS`:

```python
CONTRIBUTORS = ["Marco", "Giulia"]
```

Commit and push:

```bash
git add shared.py
git commit -m "Add square function and register Giulia as contributor"
git push origin feature/add-square-function
```

Open a PR but **do not merge yet**.

### Step 2 — Marco creates a competing branch

Marco does the same thing at the same time (on a separate branch called `feature/add-cube-function`), adding a `cube()` function and also editing the `CONTRIBUTORS` list.

### Step 3 — Merge the first PR

Marco merges **his** PR first. Now `main` has his version.

### Step 4 — Giulia's PR now has a conflict

GitHub will show: ⚠️ *"This branch has conflicts that must be resolved."*

Giulia pulls the updated `main` into her branch to fix it locally:

```bash
git checkout feature/add-square-function
git fetch origin
git merge origin/main
```

Git will print something like:

```
Auto-merging shared.py
CONFLICT (content): Merge conflict in shared.py
Automatic merge failed; fix conflicts then commit the result.
```

### Step 5 — Understand the conflict markers

Open `shared.py`. You will see something like this:

```python
<<<<<<< HEAD
CONTRIBUTORS = ["Marco", "Giulia"]
=======
CONTRIBUTORS = ["Marco"]
>>>>>>> origin/main
```

- Everything between `<<<<<<< HEAD` and `=======` is **your version**
- Everything between `=======` and `>>>>>>>` is **the incoming version** (from main)

### Step 6 — Resolve the conflict

Edit the file to produce the **correct combined result**. Delete the conflict markers entirely:

```python
CONTRIBUTORS = ["Marco", "Giulia"]   # ← keep both names, obviously
```

Do the same for the function conflict — keep **both** `square()` and `cube()`.

### Step 7 — Mark as resolved and push

```bash
git add shared.py
git commit -m "Merge main into branch, resolve contributor conflict"
git push origin feature/add-square-function
```

The PR on GitHub is now conflict-free. Merge it!

> **Key insight:** merge conflicts sound scary but they are just Git saying
> *"I found two different versions of the same line — you decide which one is right."*

---

## Exercise 3 — Being a good reviewer

When Marco opens a PR on `marco.py`, Giulia should review it. Good reviewing is a skill.

**How to leave a useful code review comment:**
1. On GitHub, go to the PR → **"Files changed"** tab
2. Click the **`+`** next to a line to leave a line comment
3. When done, click **"Review changes"** → choose:
   - ✅ **Approve** — looks good, ready to merge
   - 💬 **Comment** — questions, non-blocking suggestions
   - 🚫 **Request changes** — something must be fixed before merging

**What to look for as a reviewer:**
- Does the code do what the PR description claims?
- Is there a docstring? Is it accurate?
- Is the function name clear?
- Can you think of an edge case that might break it?
- Would a simpler solution work?

---

## Quick reference — most used commands

```bash
# ── Branches ─────────────────────────────────────────────
git branch                        # list local branches
git checkout -b feature/my-thing  # create + switch to new branch
git checkout main                 # switch back to main
git branch -d feature/my-thing   # delete a merged branch

# ── Daily work ───────────────────────────────────────────
git status                        # what has changed?
git diff                          # show exact line changes (unstaged)
git diff --staged                 # show staged changes
git add <file>                    # stage a specific file
git commit -m "Descriptive msg"   # commit staged changes
git log --oneline                 # compact history

# ── Syncing with GitHub ──────────────────────────────────
git push origin <branch>          # push your branch
git pull origin main              # update your local main
git fetch origin                  # download changes without applying them
git merge origin/main             # apply downloaded changes to current branch

# ── Oops, undo! ─────────────────────────────────────────
git restore <file>                # discard unstaged changes in a file
git restore --staged <file>       # unstage a file (keep changes)
git revert HEAD                   # create a new commit that undoes the last one
```

---

## Common mistakes (and how to fix them)

| Mistake | Fix |
|---------|-----|
| Committed to `main` by accident | `git revert HEAD` then start a branch |
| Wrong commit message | `git commit --amend -m "Better message"` (only if not pushed yet!) |
| Staged the wrong file | `git restore --staged <file>` |
| Branch is out of date with `main` | `git fetch origin && git merge origin/main` |
| Forgot to pull before starting work | `git pull origin main` — then rebase or merge |

---

## What's next?

Once you are comfortable with this workflow, explore:

- **`git rebase`** — a cleaner alternative to merge for keeping history tidy
- **`git stash`** — temporarily save work in progress without committing
- **Protected branches** — GitHub settings that enforce PR reviews before merging
- **CI/CD** — automatic tests that run on every PR (GitHub Actions)

---

*Happy learning! — Marco* 🌿
