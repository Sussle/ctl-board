# Bayuti for brokers

Draft landing page, calculator, registration and portal for mortgage brokers (CrowdtoLive® by Bayuti).

**Status: draft. Not approved for publication.** Approval order is Anouar, then SJ.

| Page | File |
| --- | --- |
| Landing page | `index.html` |
| Calculator | `calculator.html` |
| What to send | `what-to-send.html` |
| Registration | `register.html` |
| Broker portal, with commission and resources | `portal.html` |
| Free booklet page | `guide.html` |
| Booklet, 12 pages A5 | `The-client-you-had-to-turn-away.pdf` |
| Lead flow and emails (internal, delete before launch) | `lead-flow.html` |

Open `index.html` through any web server. There is no build step.

## What works and what doesn't

- The calculator, form checks and portal screens work in the browser.
- Nothing is sent or stored. Registration, referrals and uploads need a backend.
- Portal clients and dates are made up samples.
- There is no analytics on these pages yet.

## Before this goes live

- Fill every `[PLACEHOLDER]`: Bayuti contact and VAT on commission.
- Confirm the commission: 0.40% of what investors put in, £300 minimum, paid within 10 working days of completion, client linked for 36 months. Taken from the broker portal design of 17 December 2026.
- Replace the "Draft for review" line on the back page of the booklet.
- Confirm the rent rate. The calculator and comparison use 8%, which is an assumption. It is set in `calculator.html` in the `mountView` call.
- Confirm whether brokers can advise or only introduce.
- Confirm the 24 hour answer, the 5% home deposit and buying more every three months.
- Confirm the document list with Operations.
- Compliance to confirm these pages can run without the FCA risk warning.
- Check the comparison figures again. They were gathered on 29 December 2026.
- Delete `lead-flow.html`, `journey-map.html` (a redirect) and the yellow review bar in `index.html`.
- Remove the `noindex` tag from each page.

## Still to build for the lead flow

- An "Email me these numbers" box on the calculator, firing `calculator_emailed`.
- The Customer.io snippet on `guide.html`. The form already calls `identify` and `broker_guide_requested` when the snippet is there.
- Save the `utm_` values from the link with each registration, so the source is known.
- The events listed at the bottom of `lead-flow.html`.

## Notes for developers

`lib/view.js` turns the template on each page into React elements. React 18.3.1 is bundled in `lib`. Treat these pages as a working spec if you rebuild them in Next.js.
Images were generated with AI. The people are not real clients or brokers.
