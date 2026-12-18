# Bayuti listening: how the two alerts work

Page: https://sussle.github.io/ctl-board/news/listening/  (data in news/listening/data/)

Each run writes ONE JSON file into news/listening/data/ and then rebuilds data/index.json (sorted list of every .json file except index.json). Never edit index.html for data.

## Conversations (daily, morning): file YYYY-MM-DD-conversations.json
{"date":"YYYY-MM-DD","kind":"conversations","note":"one line on what was covered and anything that could not be read",
 "items":[{"title","source","date","url","theme","summary","angle"}],
 "ideas":[{"account":"Bayuti" or "CrowdtoLive®","channel":"LinkedIn|Facebook|Instagram","hook","story","from":[urls]}]}
- What to look for: people writing about buying a home in the UK, deposits, renting, first time buyers, mortgages and rates, halal or Islamic home finance, home purchase plans, Shariah compliant investing, being priced out. Last 7 days first; evergreen threads only if very relevant and marked "evergreen".
- Where: WebSearch across Mumsnet, MoneySavingExpert forums, The Student Room, Islamic Finance Guru, Quora, news reports of posts on X, TikTok or Instagram, and Reddit threads ONLY as they appear in search results. Reddit pages cannot be fetched (the web tools block them): never try to reach Reddit another way (no curl, mirrors, caches or browsers).
- 6 to 12 items, 3 to 6 story ideas (mix Bayuti and CrowdtoLive®, all channels). Paraphrase everything in your own words: no quotes from posts, no usernames, nothing that identifies a private person. Ideas must follow news/DAILY.md copy and compliance rules (no dashes, CrowdtoLive® with ®, no invented figures, product claims flagged for Anouar then SJ).

## Mentions (twice daily): file YYYY-MM-DD-mentions.json (second run of the day: YYYY-MM-DD-mentions-pm.json)
{"date","kind":"mentions","note","items":[{"title","source","date","url","sentiment":"risk|positive|neutral","summary","action"}]}
- Search terms: Bayuti; "CrowdtoLive" and "Crowd to Live" with Bayuti; "Elite Capital and Management Services"; ECMS with Bayuti; "Amana by Bayuti"; "Wakala by Bayuti"; Namyia; Taddart; Bayuti app reviews (App Store, Google Play, Trustpilot); Bayuti news; plus halal or Shariah property investing and fractional property investing UK conversations that name us.
- Ignore unrelated companies with similar names. Mark as risk anything wrong or out of date about us (minimums, returns, products, regulation wording), complaints, scam claims, or compliance worries; give a concrete "action". Positive: good reviews or coverage (action: reply, share with permission; never quote a review in marketing without the reviewer's permission and SJ's check).
- Compare with earlier mentions files so each run lists only new or changed mentions; if nothing new, write a file with an empty items list and a note saying so.

## Saving
Clone and push as news/DAILY.md says (FofeeAlly/ctl-board address, push to main). Before pushing: git pull --rebase origin main, because other runs push to the same repo.

- Story ideas are for LinkedIn, Facebook and Instagram only, as text, image or carousel posts. No TikTok and no video ideas (no reels, scripts or skits).
