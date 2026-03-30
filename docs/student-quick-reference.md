# Student Quick Reference

## 5-step workflow
```
1.  git checkout -b feature/YOUR-BRANCH
2.  Edit stories.py — write your function, delete the raise line
3.  python tests/test_stories.py   ← your tests must pass
4.  git add stories.py
    git commit -m "Add your_function() — brief description"
    git push origin feature/YOUR-BRANCH
5.  Open Pull Request on GitHub
```

## The words dict — what it looks like
```python
{
    "noun":        "rocket",
    "verb":        "stumbled",
    "adjective":   "wobbly",
    "plural_noun": "penguins",
    "name":        "Professor Crumble",
    "place":       "the cheese factory",
    "number":      "7",
    "animal":      "platypus",
    "food":        "spaghetti",
    "body_part":   "kneecap",
}
```

## How to use words in your story (Students 2, 3, 4)
```python
return (
    f"Once, {words['name']} found a {words['adjective']} {words['noun']}. "
    f"They {words['verb']} all the way to {words['place']}. "
    f"There were {words['number']} {words['plural_noun']} everywhere! "
    f"A {words['animal']} ate the {words['food']} off their {words['body_part']}."
)
```

## How to use input() (Student 1 only)
```python
while True:
    answer = input("Enter a noun: ").strip()
    if answer:      # non-empty string is truthy
        break
    print("Please type something!")
```

## Git cheat sheet
```bash
git status                             # what changed?
git add stories.py                     # stage file
git commit -m "message"                # save checkpoint
git push origin feature/YOUR-BRANCH   # send to GitHub
git branch                             # which branch?
git reset HEAD~1                       # undo last commit
git checkout -- stories.py           # discard changes (careful!)
```
