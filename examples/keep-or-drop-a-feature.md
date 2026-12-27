# Example: keep a feature, or drop it?

The numbers are made up. The steps are from [SKILL.md](../skills/clear-thinking/SKILL.md).

**The question as asked:** "Hardly anyone uses the calendar view. Should I remove it?"

**The actual decision:** Is the calendar worth what it costs to keep working?

| Facts | Assumptions | Unknowns |
| --- | --- | --- |
| 4% of users opened it last month | Those users could switch to the list | Whether that 4% includes your paying customers |
| It caused a third of last month's bugs | Removing it would be quick | How many would leave over it |

**What good looks like:** Fewer bugs, and nobody important is surprised.

**Options**

1. **Remove it now.** The bugs stop today.
2. **Keep it and fix it.** Nobody is upset, and the cost goes on.
3. **Ask the 4% first, then decide with a date.** Two weeks slower, with far fewer surprises.

**Pre-mortem:** For option 1, the 4% turn out to be the people who pay the most.

**Recommendation:** Option 3. The missing fact is who they are, and it takes one query and a few emails to find out.

**What would change this:** The feature is leaking data or breaking something else. Then turn it off today and explain.
