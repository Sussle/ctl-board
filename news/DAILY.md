# Daily refresh of the Bayuti social news board

Live link: https://sussle.github.io/ctl-board/news/  (hosted from this folder by GitHub Pages)

Each morning, ready by 08:45 London, for the cycle 12:00 today to 11:59 tomorrow:

1. Archive yesterday: copy news/index.html and news/img/ into news/archive/<yesterday YYYY-MM-DD>/ (keep relative paths working).
2. Research today's UK news: mortgage rates, Bank of England, house prices, first time buyers, renting, household debt, deposits, government housing policy. Then go to the wild side: look for the bolder, more shareable angles around the housing story (the Bank of Mum and Dad, adults living with parents, who owns Britain's housing wealth, generational and regional gaps, how world events hit mortgages, viral or odd property stories, culture and money). Lead with the boldest true angle, not the safest. Use primary or reputable sources only and keep each figure's source link.
3. Edit news/index.html (data only, keep the code):
   - `DAY='YYYYMMDD'` (next to `const COL='newsboard'`) to today's date. Never change COL: the Google Sheet storage only accepts plain lowercase letters (2 to 12) as the collection name, so the date goes in DAY.
   - Also set `PREV_DAY='YYYYMMDD'` and `PREV_PATH='archive/YYYY-MM-DD/'` to yesterday (next to DAY). These feed the "Yesterday: not posted" and "Yesterday: posted" views, which read news/days/<PREV_DAY>.json and yesterday's statuses. Keep the line `window.__BOARD={P,DAY};` right after the STORE line. export_visuals.py writes news/days/<DAY>.json for today; check yesterday's file exists before you push.
   - Header pill dates, the cycle times in `pos()` (Thu/Fri become today/tomorrow), and the hooks heading if the story changes.
   - `S` (sources), `H` (6 to 8 hooks), `P` (24 posts) with the same time slots. Bayuti account (12): li1 to li4, fb1 to fb4, ig1 to ig4 (ch 'li','fb','ig'). CrowdtoLive® account (12): cli1 to cli4 on LinkedIn (ch 'cli'), cfb1 to cfb4 on Facebook (ch 'cfb'), and the 4 chapter story on Instagram as ctl1 to ctl4 (ch 'cig'). Every card shows which account it is posted from, so never put a CrowdtoLive® post under a Bayuti channel or the other way round.
4. Photos: generate with the Figma MCP (file "Bayuti news board photos", key 5VQLLCnLiZ4t8BxGFDunao): editorial, 35mm film look, natural light, realistic, diverse UK people, families, homes, moving in or out, gardens, each matched to its post's story, with empty space at the top for text, no text or logos in the image. figma.com downloads are blocked from the cloud session, so after generate_image call get_screenshot on the new node with enableBase64Response true (maxDimension 1280, or 1536 for 9:16 stories); the full size PNG is saved in the session's tool-results folder. Convert it to news/img/photos/<MMDD>_<post id>.jpg and use that as the 7th argument of `T(...)`. Wrap one word of the big line in <u></u> for the green highlight. Every one of the 24 posts must have at least one image (tiles), including polls, group conversation starters. The first tile of every post carries a photo; plain brand tiles are only for extra data slides in carousels. If new photos cannot be downloaded, reuse the best matching ones already in news/img/photos/.
5. Compliance (news/COMPLIANCE.md): run `python3 news/tools/compliance_check.py` and fix every ERROR. Then spawn a separate AI reviewer agent with the brief in COMPLIANCE.md; it checks every figure against its source and every post against FCA financial promotion rules, Consumer Duty, the CAP Code and the brand rules, and writes news/compliance/<DAY>.json. Apply its fixes and put each verdict in the post's `cc` field so the card shows it.
6. Run `python3 news/tools/export_visuals.py` from the repo root, look at a few PNGs, then commit and push to main.

Rules for every post
- Bayuti narrative: debt, people and their money, the gap getting wider, people feeling they can't do anything about it. Answer: Own together. Owe no one. A home you own, without owing anyone. The standard line is exactly "A home you own, without owing anyone." (never "anything").
- CrowdtoLive® narrative: an easy, full process to co own a home through the app; "the product you didn't know you wanted, and now it exists". Always write CrowdtoLive® with the ®.
- Channels: LinkedIn = us against the system, smart commentary, a real question; Facebook = we are here for you, here is how; Instagram = the news made swipeable, how to, traps; CrowdtoLive® account: LinkedIn = real problems homebuyers face and how co owning answers them, with a question; Facebook = we are here for you, how CrowdtoLive® works in plain English, facts people need, one group conversation starter from a named team member; Instagram = the 4 chapter story across the cycle.
- No dash symbols anywhere in copy ("first time buyer", "2 year fix"). No alcohol imagery. Brand colours navy #000F96, green #00A569.
- Never invent figures, customers or testimonials. Every number gets a source link on its card.
- Tone: witty, pushy and bold. Us against the system, provocative questions, memes and pop culture are welcome. Bold never means misleading: no overstated words (a 2.9% fall is not a crash), no jokes about wars or tragedies, no mocking any group (including older people), no fear or pressure tactics.
- No investing promotion without the full prescribed FCA risk warning; avoid Amana and Wakala unless asked. Amana copy never uses saving, savings or saved.
- Posts that explain how CrowdtoLive® or the app works are flagged p:1 ("Sign off first"): Anouar, then SJ.
- Facebook group posts come from a named team member who says they work at Bayuti.

LinkedIn library tab
- The nav in news/index.html ends with `<a href="linkedin/">LinkedIn library</a>`. Keep it when you edit the board each morning, and keep it in archived copies (point it to `../../linkedin/` there).
- news/linkedin/ is the sales LinkedIn library: news/linkedin/index.html with one image per post in news/linkedin/img/<post id>.jpg. Its content comes from the Sussle/bayuti-linkedin-library repo; refresh it from there when posts are added or approved, with `python3 news/linkedin/tools/build_library.py <data.json>` (data.json = the JSON in <script id="data"> of that repo's board/index.html). It renders images only for new posts.

- Keep the board's team tools working when you change data: the top right "+ Add a post" and "Open edit studio" buttons, the Delete post button, the Deleted view, and the vendor/html2canvas.min.js file. Posts the team adds, deletes or edits are saved in the Google Sheet under today's DAY, so a new DAY starts clean. export_visuals.py also refreshes img/photos/index.json, the photo library the studio offers.

- Before writing posts, read the newest news/listening/data/*-conversations.json. Use its story ideas and the conversations where they fit the day's news (paraphrased, no quotes or usernames), and list the source links on those cards.
- Keep the "Listening" tab in the board's top tabs.

- NO TikTok and NO video, on any day (decided 18 Dec 2026: the team cannot make fast videos). Never write TikTok posts, reels, video scripts, skits, green screens or talking heads. Every post is text, a single image, a carousel, or Instagram stories made of still images. Never use ch 'tt'.

- CHRISTMAS WEEK (cycles starting 21, 22, 23, 24, 25, 26, 27 and 28 December 2026): fewer posts. 2 posts per channel instead of 4, so 12 posts a day: Bayuti li1 li2, fb1 fb2, ig1 ig2; CrowdtoLive® cli1 cli2, cfb1 cfb2, and a 2 chapter Instagram story ctl1 ctl2 (ch 'cig'). Use a midday slot (12:00 to 13:30) and an evening slot (18:00 to 20:30) on the cycle's first day. Lighter, warm, seasonal tone that fits a halal audience (no alcohol imagery), still news led where there is news. Back to 4 per channel from the cycle starting 29 December 2026. Update the header pill text and headline count to match.
- When clearing old images before exporting, delete only the PNGs directly inside news/img/. NEVER delete news/img/d/ (dated JPEGs that HubSpot fetches for scheduled posts) or news/img/photos/.
- The "Schedule in HubSpot" button builds HubSpot's bulk scheduling Excel file from approved posts. It needs each post's main image at news/img/d/<DAY>/<id>_1.jpg, which export_visuals.py writes. Keep the button, vendor/xlsx.full.min.js and the export step.

## Christmas week boards are PREPARED IN ADVANCE (cycles starting 21 to 28 December 2026)
The boards for those 8 days already exist as news/xmas-YYYY-MM-DD.html (images in news/img/x/YYYY-MM-DD/, dated JPEGs in news/img/d/YYYYMMDD/, post lists in news/days/YYYYMMDD.json). Anouar and SJ approve them in advance, and the team schedules the whole week in HubSpot from news/christmas.html. On those mornings DO NOT research or write new posts. Instead:
1. Archive the current board as usual.
2. Copy news/xmas-<today>.html to news/index.html, then in news/index.html change only: `const IMGDIR='img/x/<today>/';` to `const IMGDIR='img/';`, PREV_DAY and PREV_PATH to the board you just archived, the tab nav to Today (current) / Previous (the archive) / Christmas week / Listening / LinkedIn library, the <title> back to "Bayuti social news board", and the h1 to "Today's news board: 12 posts, two accounts, one cycle". Keep DAY exactly as it is, so the approvals and edits already saved for that day stay attached.
3. Delete only the PNGs directly inside news/img/, then run python3 news/tools/export_visuals.py (default page and folder) and push.
4. In the summary, say how many of the day's posts are already approved by SJ, and only flag news that makes a prepared post wrong or insensitive.
Keep the "Christmas week" tab in the board nav until the cycle starting 28 December has ended, then remove it on 29 December.
