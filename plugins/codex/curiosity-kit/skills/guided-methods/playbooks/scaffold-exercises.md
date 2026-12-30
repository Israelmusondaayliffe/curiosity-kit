# Scaffold course exercises

Use this when someone wants exercise folders for a course created, checked or renumbered. The folder order follows the course's sections, so a learner moving through the folders moves through the teaching order.

## Layout

```text
exercises/
  01-foundations/
    01.01-first-request/
      problem/
        readme.md
        main.ts
      solution/
        readme.md
        main.ts
    01.02-reading-the-reply/
      explainer/
        readme.md
      explainer.1/
        readme.md
  02-tools/
    02.01-first-tool/
```

- `XX-slug` is a section. `XX` is the section's place in the course.
- `XX.YY-slug` is an exercise. It repeats the section number, then gives the exercise's place inside that section. Slugs are short, lowercase and hyphenated.
- `problem/` holds the starting state and `solution/` holds the finished one. `explainer/` holds a walkthrough with no task. Further walkthroughs go in `explainer.1/`, `explainer.2/` and onward.
- Every folder has a `readme.md` that tells the learner what they do or see and why it matters. Every link in it points to a file that exists.
- A folder that teaches code has `main.ts`.
- An exercise with no content yet gets `explainer/readme.md` holding a title and one sentence that names the topic. The folder is then real and easy to fill later.

## Courses run with ai-hero-cli

Every exercise needs a primary folder: `problem/`, `explainer/` or `explainer.1/`. Readmes hold learner content only. Leave out empty marker files, speaker notes and the command that runs the exercise.

## Steps

1. **Read the course plan.** List the sections and exercises in order. Done when each exercise has a section number, a position and a slug.
2. **Draft the tree** in the reply and show it. Creating folders needs the person to name the target project.
3. **Create or fill.** For each exercise, write its readmes, and add `main.ts` where code is taught. Use the default stub where content is not yet written.
4. **Run the project's lint** when the project has one. Take the command from the project's own scripts or docs. When it has none, apply the check below by hand.
5. **Renumber after an insert or a removal.** After an insert, rename from the highest number down, so each folder moves into a name already freed. After a removal, rename upward starting beside the gap, so each folder moves into the name just vacated. In a git repository, use `git mv` so each file keeps its history. After each rename, search the course for the old path and update every link and reference to it.
6. **Commit** only when the person asks for a commit. Show the list of changed files first.

## Worked example

Section 3 gains an exercise on streaming. It goes between `03.01-basic-call` and `03.02-retries`.

- Rename `03.02-retries` to `03.03-retries`. When several exercises follow, rename the last one first.
- Create `03.02-streaming/` with `problem/readme.md`, `problem/main.ts`, `solution/readme.md` and `solution/main.ts`.
- A readme in `03.01` links to `../03.02-retries/problem/main.ts`. Change it to `../03.03-retries/problem/main.ts`.
- Section 4 stays untouched.

## Fallback

Without write access, return the tree, the text of every readme and the ordered rename list in the reply as suggestions, not applied. Without a course plan, number from the folders that already exist and flag every gap and duplicate number.

## Check

- Numbers within each section run without gaps or duplicates, and every exercise's `XX` matches its section folder.
- Every exercise has a primary folder, and every folder has a readme with real content.
- Every relative link resolves.
- Every exercise that teaches code has `main.ts`.
- For ai-hero-cli, no readme holds speaker notes or the run command, and no empty marker files remain.
- A search for each old path finds nothing.
