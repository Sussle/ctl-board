# Bayuti for brokers

Draft landing page, calculator, registration and portal for mortgage brokers (CrowdtoLive® by Bayuti).

**Status: draft. Not approved for publication.** Approval order is Anouar, then SJ.

| Page | File |
| --- | --- |
| Landing page | `index.html` |
| Calculator | `calculator.html` |
| What to send | `what-to-send.html` |
| Registration | `register.html` |
| Broker portal, clickable | `crm/broker.html` (`portal.html` sends people here) |
| Verification after registering: email, phone, password | `crm/verify.html` |
| Broker log in | `crm/login.html` |
| Client page: agree, send documents | `crm/client.html` |
| Admin console, clickable (internal, delete before launch) | `crm/admin.html` |
| Every rule and all sample data, for both consoles | `crm/rules.js` |
| For developers: steps, Customer.io triggers, code, tests (internal, delete before launch) | `developers.html` |
| Weekly targets for Marketing and Sales (internal, delete before launch) | `targets.html` |
| Project plan for the CEO (internal, delete before launch) | `plan.html`, tasks in `plan-data.js` |
| Free booklet page | `guide.html` |
| Booklet, 12 pages A5 | `The-client-you-had-to-turn-away.pdf` |
| Lead flow and emails (internal, delete before launch) | `lead-flow.html` |

Open `index.html` through any web server. There is no build step.

## What works and what doesn't

- The calculator, form checks and portal screens work in the browser.
- Nothing is sent or stored. Registration, referrals and uploads need a backend.
- The two consoles share made up data in the visitor's own browser. The admin console and portal update each other there. Nothing reaches a server. Uploaded files stay in that browser too, so use test files only.
- Three colour looks can be switched from the top bar. Set the final one in `rules.js` and remove the switch.
- The codes and passwords on the verification page are pretend. The real ones, and every lock on who sees what, must be on the server.
- The consoles are frozen on 17 December 2026 so the sample dates make sense.
- There is no analytics on these pages yet.

## Before this goes live

- "Book a call" opens https://meetings.hubspot.com/asadiku1. It is one person's calendar, so change it when the team grows.
- "Interest free" in the hero needs Compliance.

- Fill every `[PLACEHOLDER]`: Bayuti contact and VAT on commission.
- Confirm the commission: 0.40% of what investors put in, £300 minimum, paid within 10 working days of completion, client linked for 36 months. Taken from the broker portal design of 17 December 2026.
- Replace the "Draft for review" line on the back page of the booklet.
- The rent rate is not on any public page or in the code. Brokers never see it. The calculators use a simple income guide, £24,000 a year for every £100,000 funded, which Operations must confirm.
- Confirm whether brokers can advise or only introduce.
- Confirm the 24 hour answer, the 5% home deposit and buying more every three months.
- Confirm the document list with Operations.
- Compliance to confirm these pages can run without the FCA risk warning.
- Check the comparison figures again. They were gathered on 29 December 2026.
- Delete `plan.html`, `targets.html`, `developers.html`, `developers.html`, `plan-data.js`, `crm/`, `lead-flow.html`, `journey-map.html` (a redirect) and the yellow review bar in `index.html`.
- Remove the `noindex` tag from each page.

## Still to build for the lead flow

- An "Email me these numbers" box on the calculator, firing `calculator_emailed`.
- The Customer.io snippet on `guide.html`. The form already calls `identify` and `broker_guide_requested` when the snippet is there.
- Save the `utm_` values from the link with each registration, so the source is known.
- The events listed at the bottom of `lead-flow.html`.

## Notes for developers

`lib/view.js` turns the template on each page into React elements. React 18.3.1 is bundled in `lib`. Treat these pages as a working spec if you rebuild them in Next.js.
Images were generated with AI. The people are not real clients or brokers.
