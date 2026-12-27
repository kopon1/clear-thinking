# Example: build login, or use a service?

A worked example of the process in [SKILL.md](../skills/clear-thinking/SKILL.md). The numbers are made up.

**The question as asked:** "Should I write my own login system?"

**The actual decision:** How should a one-person app with 200 users handle accounts for the next year?

| Facts | Assumptions | Unknowns |
| --- | --- | --- |
| One developer, about 10 hours a week | Users want to sign in with Google | How many will ever pay |
| 200 users today | A service stays free at this size | Whether schools will ask for single sign-on |

**What good looks like:** Sign-in works, nobody's password leaks, and it takes less than a week in total.

**Options, each at its strongest**

1. **Build it.** Full control, no outside bill, and a good way to learn.
2. **Use a service.** Password resets, Google sign-in and security fixes are someone else's job.
3. **Do nothing.** Skip accounts and keep data on the device until someone asks to sync.

**Pre-mortem:** It is a year later and this went badly. The likely story for option 1 is a forgotten password reset bug. For option 2, it is a price change. For option 3, it is a user who lost their phone and all their work.

**Recommendation:** Use a service. Time is the scarce thing here, and login is not what makes the app good. Keep user records in your own database, so leaving later is possible.

**What would change this:** The bill passes what an hour of your time is worth each month, or a customer needs something the service can't do.
