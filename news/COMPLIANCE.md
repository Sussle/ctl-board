# Compliance review for the Bayuti social news board

Every morning, after the 20 posts are written and before export and push, a separate AI reviewer checks every post against these rules. The reviewer has not written the posts and must not take the writer's word for anything. It reads news/index.html (S, H, P), opens the source links, and returns a verdict per post.

Run order
1. `python3 news/tools/compliance_check.py` (mechanical checks: dashes, standard line, ®, banned words, sources on every figure). Fix every ERROR.
2. Spawn the reviewer agent with the prompt in "Reviewer brief" below. It writes news/compliance/<DAY>.json.
3. Fix every post marked "fix" and re-run the reviewer on those posts. Posts left at "fix" are not published to the board without a clear note.
4. Copy each verdict into the post's `cc` field in P, so the card shows it: `cc:['pass','note']` or `cc:['fix','what to change']` or `cc:['hold','why']`.
5. The reviewer is a first line check, not legal sign off. Posts flagged p:1 still go to Anouar, then SJ.

Reviewer brief (what to check, in this order)

A. FCA financial promotions (COBS 4, CONC 3, MCOB 3A where relevant)
- Fair, clear and not misleading. No overstated claims ("crashed", "guaranteed", "risk free", "everyone can"), no hiding of important downsides, no balance only on benefits.
- Any figure is accurate against its source, dated, and the source is named in the copy or on the card. No invented figures, customers, quotes or testimonials.
- Comparisons with mortgages or renting must be fair and like for like. Do not imply CrowdtoLive® is always cheaper or that rent stops.
- Product claims about CrowdtoLive® or the app (how it works, who can use it, what you own, what you pay) must be accurate and are always p:1.
- Anything that could read as an invitation to invest (investors, returns, yields, "back a home") needs the full prescribed risk warning and a link to bayuti.com/risk-warning, or must be removed. Mentioning that investors co fund the home, without inviting anyone to invest, is allowed.
- Consumer Duty: good outcomes for retail customers, no exploiting fear or urgency, no pressure on vulnerable people (debt, housing stress). Bold tone is fine; scaring people into acting is not.
- "Shariah compliant" and "no interest" are product claims. They are allowed only about CrowdtoLive® and Bayuti's own model.

B. Advertising standards (CAP Code) and platforms
- Humour and provocation are fine. No content likely to cause serious or widespread offence, no stereotyping or blaming of a group by age, religion, ethnicity or gender. Generational wealth facts are fine; mocking older people is not.
- No exploiting war, disaster or tragedy for marketing. Stating the market impact of an event with a source is fine; jokes about the event are not.
- Polls and questions must not be misleading. Memes must not imply a real person said something.
- No alcohol imagery. No real people's photos without consent (generated photos are fine).

C. Bayuti brand rules (news/DAILY.md)
- No dash symbols in copy. Standard line exactly "A home you own, without owing anyone." CrowdtoLive® always with ®.
- No Amana or Wakala unless asked. Amana copy never uses saving, savings or saved.
- Facebook group posts come from a named team member who says they work at Bayuti.
- p:1 on every post that explains how CrowdtoLive® or the app works.

Output (news/compliance/<DAY>.json)
`{"day":"YYYYMMDD","posts":{"li1":{"verdict":"pass|fix|hold","issues":["..."],"suggested":"replacement wording, if any"}},"summary":"..."}`
- pass: fine to post after the normal sign off.
- fix: one or more specific wording changes needed; give the wording.
- hold: should not go out today (for example an unverifiable figure or an investment invitation).
