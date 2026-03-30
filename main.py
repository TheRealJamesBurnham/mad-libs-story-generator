"""
=============================================================
  MAD LIBS STORY GENERATOR  —  main.py  (Manager file — do not edit)
=============================================================
Student assignments in stories.py:
  Student 1 (team leader) → get_words()         branch: feature/get-words
  Student 2               → build_adventure()   branch: feature/adventure-story
  Student 3               → build_mystery()     branch: feature/mystery-story
  Student 4               → build_sci_fi()      branch: feature/sci-fi-story

How functions connect:
  get_words()  returns a dict of 10 words
  build_*()    receives that dict, returns a story string

Run:
  python main.py          interactive menu
  python main.py --all    run all three stories back to back
  python main.py --save   save stories to output/ folder
=============================================================
"""
import sys, os
from datetime import datetime
from stories import get_words, build_adventure, build_mystery, build_sci_fi

def print_header():
    print("\n" + "="*56)
    print("   MAD LIBS STORY GENERATOR")
    print("   Where YOUR words make the story!")
    print("="*56 + "\n")

def print_story(title, story):
    # main.py receives the story string directly from build_*()
    border = "-"*56
    print(f"\n{border}\n  {title.upper()}\n{border}\n")
    words = story.split(); line = "  "
    for word in words:
        if len(line) + len(word) + 1 > 54:
            print(line); line = "  " + word + " "
        else:
            line += word + " "
    if line.strip(): print(line)
    print(f"\n{border}\n")

def save_story(title, story, words):
    os.makedirs("output", exist_ok=True)
    ts   = datetime.now().strftime("%Y%m%d-%H%M%S")
    name = f"output/{title.lower().replace(' ','-')}-{ts}.txt"
    with open(name,"w") as f:
        f.write(f"MAD LIBS\n{'='*40}\nStory: {title}\n{datetime.now()}\n{'='*40}\n\n")
        f.write("WORDS:\n")
        for k,v in words.items(): f.write(f"  {k:<18} {v}\n")
        f.write(f"\nSTORY:\n{'-'*40}\n{story}\n")
    print(f"  Saved: {name}")

def run_story(builder_fn, title, should_save):
    print(f"\n  Get ready for a {title}!")
    print("  Answer each question to fill in the blanks.\n")
    words = get_words()        # Student 1's function returns dict
    story = builder_fn(words)  # Student 2/3/4's function returns str
    print_story(title, story)
    if should_save:
        save_story(title, story, words)

def show_menu():
    print("  Choose a story:\n")
    print("  1)  Adventure   2)  Mystery   3)  Sci-Fi")
    print("  4)  All three!  0)  Quit\n")
    return input("  Enter choice: ").strip()

if __name__ == "__main__":
    args = sys.argv[1:]
    save = "--save" in args
    print_header()
    if "--all" in args:
        run_story(build_adventure, "Adventure Story", save)
        run_story(build_mystery,   "Mystery Story",   save)
        run_story(build_sci_fi,    "Sci-Fi Story",    save)
    else:
        while True:
            c = show_menu()
            if   c=="0": print("\n  Goodbye!\n"); break
            elif c=="1": run_story(build_adventure,"Adventure Story",save)
            elif c=="2": run_story(build_mystery,  "Mystery Story",  save)
            elif c=="3": run_story(build_sci_fi,   "Sci-Fi Story",   save)
            elif c=="4":
                run_story(build_adventure,"Adventure Story",save)
                run_story(build_mystery,  "Mystery Story",  save)
                run_story(build_sci_fi,   "Sci-Fi Story",   save)
            else: print("\n  Invalid. Enter 0-4.\n")
