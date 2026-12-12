# Writing articles

What worked for [My Agents Prompt Each Other More Than I Prompt Them](../content/posts/one-prompt-a-whole-team/index.md),
written down so the next article starts from it. Use it as the brief when drafting with an agent.

## The structure

Use this outline to plan the article and check for gaps. **Keep the outline labels and writing instructions out of published copy.** This applies to new articles and revisions of existing ones, including headings, subheadings, captions, and narration.

For example, “good, better, best” is a private reminder to show how the approach evolved. Give each stage a heading that tells the reader what changed. In the Herdr article, “How I handed off code review” introduces three stages. “I reviewed every diff myself”, “A second agent reviewed the code”, and “One agent coordinated the team” tell the story even in the table of contents.

| Order | Purpose in the draft | What the reader should learn |
|---|---|---|
| 1 | Proof | Open with numbers from real usage that establish the scale of the work. |
| 2 | Results | Show the outcome in a demo before explaining how it works. |
| 3 | Contradiction | Identify the assumption the evidence challenged and explain what changed your mind. |
| 4 | Progression | Show what you tried, what each change fixed, and which problem remained. |
| 5 | Re-hook | Follow the demo with a smaller example from everyday use. |
| 6 | Getting started | Give readers commands, links, and a way to verify their first result. |
| 7 | Constraints | Name the failures you encountered and the safeguards you now use. |
| 8 | Recap | Return to the opening claim and leave the reader with one action. |
| 9 | Optional postscript | Tease a related topic in two or three sentences. |

Write the opening and closing last. Check that the evidence in the middle supports both.

## Principles

### Show, don't claim

- **Lead with evidence from my own history.** Count it (Claude Code and Codex histories, git, logs). A table of four numbers beats a paragraph of adjectives.
- **Round honestly.** If a number comes from a classifier or a heuristic, say "about" and keep the exact figures and the method in the draft notes.
- **Record it.** A terminal workflow gets an asciinema recording (`{{< asciinema src="x.cast" >}}`). Set `start` and `poster` so the player opens on the interesting frame, not a blank prompt.
- **Use a diagram instead of a third demo** when the point is how parts relate, not what it looks like. Mermaid sequence diagrams work well for "who talks to whom and who trusts whom".
- **Quote real prompts and real output**, verbatim, not cleaned-up examples. Typos in quoted prompts can stay.

### Explain what the reader just watched

- Right after each demo, say in one paragraph what happened.
- **Explain every project-specific thing on screen** (custom Make targets, private tooling). The reader does not know `make branch-test` is mine, not a feature of the tool.
- **Name the likely misunderstanding and kill it.** "There is no `docker exec` anywhere in that recording." If a reader could wrongly guess how it works, say how it does not work.
- Show the exact commands the agent ran, in a code block, after the recording.

### Make it easy to follow

- **Bold the one sentence per section that carries the point.** A skimmer reading only the bold should get the argument.
- Short paragraphs. Plain words. One idea per paragraph.
- Use a table when comparing options, roles or keys; use a list for rules.
- **Break up long sections visually.** The Herdr article used one meme per stage of code review, each captioned to the exact point of that step (the Obama self-medal for "an agent reviewing its own code"). Memes go at the top of their sub-section.
- Merge sections that say the same thing. Two lists of advice in different places become one.
- Cut anything that does not serve the arc, however much I like it. The P.S. started as a section and became three sentences.

### Get-started sections

- Numbered steps, each with a heading, one command block, and a link to the official docs.
- Give the convenient install and the auditable one (the `curl | sh` line, and where to read the script first).
- Include a **check step** ("it should print `1`; if it prints nothing, you started it outside Herdr").
- End with first prompts to try, in order of how much they do, and the learning order after that.
- Promise only what the steps deliver: "This will not get you to the full setup. It gets you to …"

### Honesty

- Do not overstate. "I don't type any of my prompts" became "I don't type most of them".
- Say where it breaks. Explain which failure led you to adopt each safeguard.
- Mark limits on the claim: "Unattended has an asterisk, and it should."

## Titles

- **Pick the title after the article is finished**, from its strongest claim. The working title ("One prompt, a whole team") became the description and the closing line.
- A good title is a surprising, checkable statement backed by the article's numbers: "My Agents Prompt Each Other More Than I Prompt Them".
- Ask for several options and pick one; do not let the first draft's title stick by default.
- Rename the folder slug to match only before publishing; after that, the URL is fixed.

## Images and media

- Save images in the page bundle next to `index.md`, never hotlinked (memes from imgflip are downloaded).
- Every image needs real alt text describing what it shows and what the caption says (`make check-alt-text` fails on placeholders).
- A screenshot of a tool makes a mention of it worth reading (the Earheart overlay).
- Recordings: scan `.cast` files before committing for keys, tokens, connection strings, emails, IPs, customer names and private repo details. Note what remains visible in the draft notes.

## Workflow

1. Agent drafts the whole article against the structure above, with placeholders for recordings.
2. Record demos; agent writes the explanation around each one.
3. Check the draft against the outline for gaps. Read the headings on their own and rewrite any that describe the writing process instead of the subject.
4. Look at it rendered on the dev server (`make dev`), at desktop and phone width: text width, title width, heading styles, spacing around links. Fix CSS site-wide, not per post, and open an issue for other pages that may share the problem.
5. Tightening pass: shorter, merged, bolded, easier to follow.
6. Pick the title.
7. Pre-publish checklist (below), then PR.
8. Social posts and analytics (below).

Keep a `<!-- DRAFT NOTES -->` comment at the top while drafting: recording status, structure, the source and method of every number, and open questions.

## Pre-publish checklist

- [ ] The article covers the outline in order and the ending follows from the evidence.
- [ ] Read the rendered table of contents and section headings. Remove outline labels, ranking prefixes such as “Good”, “Better”, and “Best”, and any other drafting instructions. Check captions and narration too.
- [ ] When renaming a published heading, preserve its existing fragment identifier with Hugo’s `{#existing-id}` syntax so shared links still work.
- [ ] Every number is traceable to its source in the draft notes, and rounded honestly.
- [ ] Private projects named only with consent; recordings and screenshots scanned.
- [ ] **Delete the DRAFT NOTES comment.** Hugo drops it from the page, but the repo is public, so it is readable in the source.
- [ ] `description` is 160 characters or fewer (`make check-positioning`).
- [ ] All images have alt text (`make check-alt-text`).
- [ ] `draft = false`, `make test` and `make build` pass.
- [ ] Rendered page checked at desktop and phone width; images and recordings load.

