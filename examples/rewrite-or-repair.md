# Example: rewrite it, or repair it?

The numbers are made up. The steps are from [SKILL.md](../skills/clear-thinking/SKILL.md).

**The question as asked:** "This code is a mess. Should we start over?"

**The actual decision:** What is the cheapest way to add three new features this year without breaking what people use?

| Facts | Assumptions | Unknowns |
| --- | --- | --- |
| Four years old, 300 daily users | A rewrite would take two months | How many rules live only in the old code |
| Most bugs come from one file | The new version would be cleaner | Whether new features could stop that long |

**What good looks like:** The features ship, and bug reports go down.

**Options**

1. **Rewrite all of it.** A clean start, and no new features until it is done.
2. **Replace the worst file, with tests first.** Small and boring, and it goes where the bugs are.
3. **Leave it.** Free today, a little more expensive every month.

**Pre-mortem:** For option 1, month five arrives, the rewrite is almost done, and customers are asking where an odd old behavior went.

**Recommendation:** Option 2. The pain is in one place, so fix that place. Tests written on the way tell you what the old code really does.

**What would change this:** The platform it runs on is being shut down, or the bugs turn out to be spread evenly.
