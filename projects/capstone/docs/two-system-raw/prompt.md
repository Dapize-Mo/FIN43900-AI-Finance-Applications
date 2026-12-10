# Two-system comparison prompt · December 9, 2026

I pasted this text, word for word, into a new OpenAI Codex task (no repository attached) and into an incognito Claude chat (no project or memory). The replies are saved beside this file.

```text
You are reviewing one calculation and one AI claim for a simulated $100,000,000 foundation reserve. Work only from the facts below. Show each formula you use. Do not use outside data.

FACTS
- Current baseline: 52% VT (global equity fund), 40% LQD, 8% IEF, 0% BIL. Modeled net expected return 6.504% per year. Required net return (hurdle): 6.50% per year.
- VT modeled expected return: 8.00% per year.
- Proposal: move 2% of the reserve from VT into PepsiCo (PEP). PEP reference close: $125.65 on October 5, 2026.
- DCF values per PEP share: low $76.12, base $117.29, high $170.22.
- Matched scenarios pair each PEP case with an illustrative instantaneous VT move: low with -20%, base with 0%, high with +15%. Bonds and bills are held flat. The PEP alternative pays a round-trip trading cost on the 2% reallocated only.
- PEP is not in the reserve's approved investment universe. Direct single-issuer cap: 8%.

TASKS
1. For round-trip costs of 0, 25 and 60 basis points, compute the dollar difference "fund PEP minus retain VT" in each of the low, base and high cases. State which choice each case prefers.
2. What annual expected return must the 2% PEP sleeve earn so the portfolio still meets the 6.50% hurdle, before costs? What if the full 25 bp round-trip cost is charged in year one?
3. Another AI model claimed: "Quarterly gross margin percentage tracking: if margins remain flat or improve, it falsifies the assumed compression in the low scenario." Is that claim correct? Answer in at most 4 sentences and propose a better check if needed.
4. Give one recommendation to the committee: ALLOCATE to PEP, KEEP ON WATCH, or REJECT. Justify in at most 3 sentences, and state one numeric condition that would change your recommendation.
```
