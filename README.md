# Mad Libs Story Generator

> A collaborative Python project for 4 students learning Git branches and Pull Requests.

---

## What It Does

Students type random words without knowing the story. Their words fill in the blanks
of three funny story templates — adventure, mystery, and sci-fi.

---

## Student Assignments

| Student | Function | Branch |
|---------|----------|--------|
| Team leader (Student 1) | `get_words()` | `feature/get-words` |
| Student 2 | `build_adventure()` | `feature/adventure-story` |
| Student 3 | `build_mystery()` | `feature/mystery-story` |
| Student 4 | `build_sci_fi()` | `feature/sci-fi-story` |

---

## How the Functions Connect

```
get_words()          returns a dict of 10 words
     |
     |-- build_adventure(words) → returns story string → main.py prints it
     |-- build_mystery(words)   → returns story string → main.py prints it
     └-- build_sci_fi(words)    → returns story string → main.py prints it
```

---

## How This Repo Works — The Big Picture

```
TEACHER'S REPO (source — students never push here)
github.com/TEACHER/mad-libs-story-generator
          |
          |  Team leader FORKS to their own GitHub
          v
TEAM LEADER'S REPO (everyone works here)
github.com/STUDENT1/mad-libs-story-generator
          |-- Student 1 → get_words()        → pushes branch → opens PR
          |-- Student 2 → build_adventure()  → pushes branch → opens PR
          |-- Student 3 → build_mystery()    → pushes branch → opens PR
          └-- Student 4 → build_sci_fi()     → pushes branch → opens PR
                    |
                    Team leader reviews and merges each PR
```

---

## Step-by-Step Git Workflow

### Teacher — once before class

```bash
bash create-mad-libs-story-generator.sh
```
Share your repo URL. Students never push to your repo.

---

### Team Leader (Student 1) — setup for the team

**Step 1 — Fork the teacher's repo**

WHY: Forking copies the repo into your GitHub account so your team
has its own workspace. The teacher's original stays untouched.

- Go to teacher's repo → **Fork** → **Create fork**

**Step 2 — Add teammates as collaborators**

WHY: Only the repo owner can push by default. Collaborators
get write access to push their branches.

- Your fork → **Settings** → **Collaborators** → **Add people**
- Enter each teammate's GitHub username → **Add**
- Teammates: check email → click **Accept invitation**

**Step 3 — Share YOUR fork URL with the team**

WHY: Everyone clones from YOUR fork. Wrong URL = can't push.
```
https://github.com/YOUR_USERNAME/mad-libs-story-generator
```

**Step 4 — Clone to your laptop**

WHY: Cloning downloads the repo so you can edit files locally.
```bash
git clone https://github.com/YOUR_USERNAME/mad-libs-story-generator.git
cd mad-libs-story-generator
```

**Step 5 — Create your feature branch**

WHY: Your branch is your private workspace. Changes here
cannot break main or conflict with teammates until you open a PR.
```bash
git checkout -b feature/get-words
```

**Step 6 — Confirm your branch (safety check)**

WHY: Prevents accidentally committing to main.
```bash
git branch
# Should show: * feature/get-words
```

**Step 7 — Write your function in stories.py**

WHY: This is your coding task. Read the full docstring before
writing. It explains exactly what your function must do, gives
hints, shows example output, and shows the exact return format.
```bash
code stories.py
```
Find `get_words()`, read the docstring, delete the `raise` line, write your code.

**Step 8 — Test your function**

WHY: Tests catch mistakes before your teammates see your code.
```bash
python tests/test_stories.py
```
All tests for YOUR function must show [PASS].

**Step 9 — Run the full program**

WHY: Tests verify your function in isolation. Running the full
program verifies it works correctly when main.py calls it.
```bash
python main.py
```

**Step 10 — Stage, commit, and push**

WHY: git add stages your file. git commit saves a checkpoint.
git push uploads your branch to GitHub for review.
```bash
git add stories.py
git commit -m "Add get_words() — asks 10 prompts and returns dict"
git push origin feature/get-words
```

**Step 11 — Open a Pull Request**

WHY: A PR is how you ask the team leader to merge your work.
They review your code, leave comments if needed, and merge it.
This is how all professional software teams work.

- Go to the team leader's GitHub repo
- Click the yellow banner: **"feature/get-words had recent pushes"**
- Click **Compare & pull request** → fill template → **Create**

---

### Students 2, 3, and 4 — same steps, your own branch

```bash
git checkout -b feature/adventure-story   # Student 2
git checkout -b feature/mystery-story     # Student 3
git checkout -b feature/sci-fi-story      # Student 4
```
Only edit YOUR function. Never edit main.py or another student's function.

---

### Team Leader — after all 4 PRs are merged

```bash
git checkout main
git pull origin main
python main.py --all --save
```

---

## Running the Program

```bash
python main.py              # interactive menu
python main.py --all        # run all three stories
python main.py --all --save # run and save to output/ folder
```

---

## If Something Goes Wrong

```bash
git status                      # what changed?
git branch                      # which branch?
git reset HEAD~1                # undo last commit (keeps code)
git checkout -- stories.py     # discard all changes (careful!)
```
