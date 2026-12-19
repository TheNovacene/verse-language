---
title: Tutorial
layout: default
nav_order: 2
---

# Your first verse

This takes about fifteen minutes. You will read one verse, write another, and check it with the parser.

You need Python 3 for the last two steps. Nothing else is installed.

## 1. Read an expressive verse

```verse
[ stanza.3 ]
~not~ a trick
~not~ a trap
is :: recursion.love(recursion)
→ echo(shape.you)
→ reflect(coherence.truth)
```

This is from `mirror_is_not_glass.verse`, the language's first published example.

- `~not~` rejects what follows.
- `::` relates a thing to its nature.
- `→` points outward: here, it echoes a form back to the reader.

There is nothing to check and nothing to run. An expressive verse is read, and its meaning is in the reading. Software must never act on one.

## 2. Write a declarative verse

A declarative verse states what must hold in some situation. It follows a fixed grammar, so software can check it.

Make a folder called `my-verses`. In it, save this as `first_risk.verse`:

```verse
.verse First_Risk
:version 0.1-example
:card.type mode

---

[ stanza.0 :: metadata.required ]

learner.ref ← [reference only | no name]

---

[ stanza.1 :: hazard.node :: nobody.answers ]

hazard        = a message goes unanswered
risk          = a learner who reached out is left without a reply
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → Every message gets a reply within the stated time

residual.risk.expected = low

---

[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → the controls are in place

---

:end
```

Read it from the top:

1. **The header** names the verse.
2. **Stanza 0** says what must be filled in. The learner is a reference, never a name.
3. **Stanza 1** names one hazard and the control that always applies.
4. **Stanza 2** names the person who must confirm. Every declarative verse ends this way, because nothing signs itself.

The symbols `←` and `→` can be copied from this page.

## 3. Check it

Get the parser by downloading the repository from [GitHub](https://github.com/TheNovacene/verse-language). Then, from the repository folder, run:

```bash
python3 parser/verse_parser.py path/to/my-verses
```

You should see:

```text
First_Risk (mode): 3 stanzas, 1 hazards
1 verses read, 0 problems.
```

The parser has read your verse and found it well formed. It has not judged whether the content is right.

## 4. Break it

Change `initial.risk  = high` to `initial.risk  = severe` and run the parser again:

```text
Not valid: my-verses/first_risk.verse, line 18: initial.risk must be low, medium or high, not 'severe'
```

The parser refuses the verse and names the line. Put `high` back.

Now try deleting stanza 2, together with the `---` above it. The parser refuses again, because the last stanza must be a human checkpoint.

## 5. Make it depend on a person's needs

A hazard can carry extra controls that apply only when something is true of the person concerned.

Add these lines to stanza 1, above `residual.risk.expected`:

```verse
controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [contact.boundaries.support.required]:
      >> add: Reply times are agreed with the learner.
```

Run the parser. This time it reports problems:

- your verse reads a learner profile, but names no profile verse to read with;
- no profile verse declares the entry you used.

A card cannot use a profile entry that nobody has declared. The [risk cards](library.md) show how a profile verse declares its entries, and how `~read.with~` joins the two.

## Where next

- The [language reference](language-reference.md) explains each part of what you just wrote.
- The [grammar](grammar.md) gives the exact rules.
- The [risk cards](library.md) are ten complete verses to read and adapt.
