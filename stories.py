"""
=============================================================
  MAD LIBS STORY GENERATOR  —  stories.py  (YOUR file to edit)
=============================================================
Each student writes ONE function.

THE WORDS DICT — get_words() returns this, build_*() receives it:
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

Branch names:
  Student 1 (team leader) → feature/get-words
  Student 2               → feature/adventure-story
  Student 3               → feature/mystery-story
  Student 4               → feature/sci-fi-story
=============================================================
"""


# =============================================================
# STUDENT 1 (team leader) — get_words()
# Branch: feature/get-words
# =============================================================
def get_words() -> dict:
    """
    Ask the user to type 10 random words WITHOUT telling them what
    the story is about. Return all the words in a dict.

    RULES:
      - Use input() to ask for each word one at a time
      - Do NOT reveal the story topic — keep it mysterious!
      - If the user leaves an answer blank, ask again
      - Strip whitespace from each answer using .strip()
      - The dict must have EXACTLY these 10 keys:
          noun, verb, adjective, plural_noun, name,
          place, number, animal, food, body_part

    PROMPTS TO USE (copy these exactly so the keys match):
      "Enter a noun (a person, place, or thing): "
      "Enter a verb in past tense (an action word, e.g. 'ran'): "
      "Enter an adjective (a describing word, e.g. 'purple'): "
      "Enter a plural noun (more than one thing, e.g. 'bananas'): "
      "Enter a famous name (real or made up): "
      "Enter a place (city, planet, building, etc.): "
      "Enter a number: "
      "Enter an animal: "
      "Enter a type of food: "
      "Enter a body part: "

    HOW TO KEEP ASKING UNTIL THE USER TYPES SOMETHING:
      while True:
          answer = input("Enter a noun: ").strip()
          if answer:       # if the string is not empty
              break
          print("Please type something!")

    RETURN FORMAT — main.py passes this dict to build_adventure(),
    build_mystery(), and build_sci_fi(). All 10 keys must be present.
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
      RULES:
        - Exactly 10 keys, named exactly as listed above
        - Every value is a non-empty string

    TODO: delete the raise line and write your code.
    """
    raise NotImplementedError(
        "STUDENT 1: get_words() not done.\n"
        "  Branch: feature/get-words  |  File: stories.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return {
    #     "noun":        noun,         # str — what user typed
    #     "verb":        verb,
    #     "adjective":   adjective,
    #     "plural_noun": plural_noun,
    #     "name":        name,
    #     "place":       place,
    #     "number":      number,
    #     "animal":      animal,
    #     "food":        food,
    #     "body_part":   body_part,
    # }
    #
    # Concrete example (if user typed these answers):
    # return {
    #     "noun":        "rocket",
    #     "verb":        "stumbled",
    #     "adjective":   "wobbly",
    #     "plural_noun": "penguins",
    #     "name":        "Professor Crumble",
    #     "place":       "the cheese factory",
    #     "number":      "7",
    #     "animal":      "platypus",
    #     "food":        "spaghetti",
    #     "body_part":   "kneecap",
    # }


# =============================================================
# STUDENT 2 — build_adventure()
# Branch: feature/adventure-story
# =============================================================
def build_adventure(words: dict) -> str:
    """
    Build and return a funny adventure story using all 10 words.

    PARAMETER:
      words (dict) — the dict returned by get_words().
                     Access words like this: words["noun"]

    RULES:
      - Write 5-8 sentences
      - Use ALL 10 words at least once
      - The sillier the better!
      - Use f-strings to insert words into your template

    AVAILABLE WORDS:
      words["noun"]         words["verb"]        words["adjective"]
      words["plural_noun"]  words["name"]        words["place"]
      words["number"]       words["animal"]      words["food"]
      words["body_part"]

    STORY IDEA:
      A brave hero sets out on a quest. They travel to a strange
      place, meet a wild creature, face a ridiculous challenge,
      and save the day in a completely unexpected way.

    RETURN FORMAT — main.py receives this string and prints it.
      A single string containing the full story with all words filled in.
      The string can span multiple lines using ( ) and f-strings.
      Every one of the 10 words must appear at least once.

    CONCRETE EXAMPLE (with sample words from get_words()):
      return (
          f"Once upon a time, a {words['adjective']} hero named "
          f"{words['name']} set off on a great quest carrying only a "
          f"{words['noun']} and {words['number']} {words['plural_noun']}. "
          f"They traveled all the way to {words['place']} where a wild "
          f"{words['animal']} {words['verb']} right onto their "
          f"{words['body_part']}. Luckily they had brought some "
          f"{words['food']} to calm it down. And that is how "
          f"{words['name']} saved the world!"
      )
      # With sample words this would produce:
      # "Once upon a time, a wobbly hero named Professor Crumble set off
      #  on a great quest carrying only a rocket and 7 penguins. They
      #  traveled all the way to the cheese factory where a wild platypus
      #  stumbled right onto their kneecap. Luckily they had brought some
      #  spaghetti to calm it down. And that is how Professor Crumble
      #  saved the world!"

    TODO: delete the raise line and write your story template.
    """
    raise NotImplementedError(
        "STUDENT 2: build_adventure() not done.\n"
        "  Branch: feature/adventure-story  |  File: stories.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return (
    #     f"First sentence using {words['noun']} and {words['adjective']}. "
    #     f"Second sentence using {words['name']} and {words['place']}. "
    #     f"Keep going until all 10 words appear at least once!"
    # )
    #
    # Concrete example with ALL 10 words used:
    # return (
    #     f"Once upon a time, a {words['adjective']} hero named "
    #     f"{words['name']} set off carrying a {words['noun']} and "
    #     f"{words['number']} {words['plural_noun']}. They traveled to "
    #     f"{words['place']} where a {words['animal']} {words['verb']} "
    #     f"onto their {words['body_part']}. Luckily {words['food']} "
    #     f"saved the day!"
    # )


# =============================================================
# STUDENT 3 — build_mystery()
# Branch: feature/mystery-story
# =============================================================
def build_mystery(words: dict) -> str:
    """
    Build and return a funny mystery story using all 10 words.

    PARAMETER:
      words (dict) — the dict returned by get_words().

    RULES:
      - Write 5-8 sentences
      - Use ALL 10 words at least once
      - Include a crime, a detective, and a silly twist ending

    STORY IDEA:
      A famous detective is called to a crime scene. Something has
      gone missing. Clues are gathered. A suspect is questioned.
      The culprit is revealed in a completely unexpected final sentence.

    RETURN FORMAT — main.py receives this string and prints it.
      A single string with all 10 words filled in.

    CONCRETE EXAMPLE (with sample words from get_words()):
      return (
          f"Detective {words['name']} was called to {words['place']} "
          f"at {words['number']} o'clock in the morning. A "
          f"{words['adjective']} {words['noun']} had gone missing! "
          f"Witnesses saw a {words['animal']} who {words['verb']} near "
          f"the scene. After examining {words['number']} "
          f"{words['plural_noun']}, the detective found {words['food']} "
          f"on the {words['body_part']}. The culprit was the "
          f"{words['animal']} all along!"
      )
      # With sample words this produces:
      # "Detective Professor Crumble was called to the cheese factory
      #  at 7 o'clock in the morning. A wobbly rocket had gone missing!
      #  Witnesses saw a platypus who stumbled near the scene. After
      #  examining 7 penguins, the detective found spaghetti on the
      #  kneecap. The culprit was the platypus all along!"

    TODO: delete the raise line and write your story template.
    """
    raise NotImplementedError(
        "STUDENT 3: build_mystery() not done.\n"
        "  Branch: feature/mystery-story  |  File: stories.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return (
    #     f"First sentence using {words['name']} and {words['place']}. "
    #     f"Second sentence using {words['noun']} and {words['adjective']}. "
    #     f"Keep going until all 10 words appear at least once!"
    # )
    #
    # Concrete example with ALL 10 words used:
    # return (
    #     f"Detective {words['name']} arrived at {words['place']} where "
    #     f"a {words['adjective']} {words['noun']} was stolen. The only "
    #     f"clue: {words['number']} {words['plural_noun']}. A "
    #     f"{words['animal']} {words['verb']} and left {words['food']} "
    #     f"on the {words['body_part']}. Case closed!"
    # )


# =============================================================
# STUDENT 4 — build_sci_fi()
# Branch: feature/sci-fi-story
# =============================================================
def build_sci_fi(words: dict) -> str:
    """
    Build and return a funny sci-fi story using all 10 words.

    PARAMETER:
      words (dict) — the dict returned by get_words().

    RULES:
      - Write 5-8 sentences
      - Use ALL 10 words at least once
      - Think aliens, spaceships, distant planets, and chaos!

    STORY IDEA:
      A spacecraft lands on a strange planet. The crew discovers
      an alien civilization that communicates in ridiculous ways.
      First contact goes completely sideways in a hilarious way.

    RETURN FORMAT — main.py receives this string and prints it.
      A single string with all 10 words filled in.

    CONCRETE EXAMPLE (with sample words from get_words()):
      return (
          f"In the year {words['number']}042, Commander {words['name']} "
          f"piloted a {words['adjective']} {words['noun']} to "
          f"{words['place']}. The aliens communicated only by "
          f"{words['verb']}. Their leader, a giant {words['animal']}, "
          f"offered {words['plural_noun']} as a peace offering. "
          f"Commander {words['name']} accepted but sat on the "
          f"{words['food']}, injuring their {words['body_part']}. "
          f"Despite this, peace was achieved."
      )
      # With sample words this produces:
      # "In the year 7042, Commander Professor Crumble piloted a wobbly
      #  rocket to the cheese factory. The aliens communicated only by
      #  stumbled. Their leader, a giant platypus, offered penguins as a
      #  peace offering. Commander Professor Crumble accepted but sat on
      #  the spaghetti, injuring their kneecap. Despite this, peace was
      #  achieved."

    TODO: delete the raise line and write your story template.
    """
    raise NotImplementedError(
        "STUDENT 4: build_sci_fi() not done.\n"
        "  Branch: feature/sci-fi-story  |  File: stories.py"
    )

    # ── YOUR RETURN GOES HERE ─────────────────────────────────
    # return (
    #     f"First sentence using {words['number']} and {words['name']}. "
    #     f"Second sentence using {words['noun']} and {words['place']}. "
    #     f"Keep going until all 10 words appear at least once!"
    # )
    #
    # Concrete example with ALL 10 words used:
    # return (
    #     f"In year {words['number']}000 Commander {words['name']} flew "
    #     f"a {words['adjective']} {words['noun']} to {words['place']}. "
    #     f"An alien {words['animal']} {words['verb']} and threw "
    #     f"{words['plural_noun']} at them. They survived by eating "
    #     f"{words['food']} and hiding their {words['body_part']}."
    # )
