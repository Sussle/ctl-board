# Bayuti for brokers

Draft landing page, calculator, registration and portal for mortgage brokers (CrowdtoLive® by Bayuti).

**Status: draft. Not approved for publication.** Approval order is Anouar, then SJ.

| Page | File |
| --- | --- |
| Landing page | `index.html` |
| Calculator | `calculator.html` |
| What to send | `what-to-send.html` |
| Registration | `register.html` |
| Broker portal | `portal.html` |
| Lead flow and emails (internal, delete before launch) | `lead-flow.html` |

Open `index.html` through any web server. There is no build step.

## What works and what doesn't

- The calculator, form checks and portal screens work in the browser.
- Nothing is sent or stored. Registration, referrals and uploads need a backend.
- Portal clients and dates are made up samples.
- There is no analytics on these pages yet.

## Before this goes live

- Fill every `[PLACEHOLDER]`: broker fee and Bayuti contact.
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
- Save the `utm_` values from the link with each registration, so the source is known.
- The events listed at the bottom of `lead-flow.html`.

## Notes for developers

`lib/view.js` turns the template on each page into React elements. React 18.3.1 is bundled in `lib`. Treat these pages as a working spec if you rebuild them in Next.js.
Images were generated with AI. The people are not real clients or brokers.
