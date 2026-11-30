# Watchlist

Cases that are not yet eligible under `METHOD.md` §1, tracked so that the
dataset's gaps are visible. A case moves to `records/` when a court ruling,
regulatory finding or official report gives a second, independent account of
the facts. Nothing here is coded, and nothing here is a finding.

The cases listed are the ones closest to the project's core concerns: sexual
exploitation of minors, and AI systems that harm the people who talk to them.

| Case | System | Why not yet eligible | What would make it eligible |
|---|---|---|---|
| Jane Does v. SpaceXAI (formerly xAI) and Stability AI | Grok; Stable Diffusion | Allegations in a complaint only; no U.S. ruling | A ruling on a motion to dismiss, or a U.S. regulatory finding |
| *Garcia v. Character Technologies* and related suits (FL, CO, NY, TX) | Character.AI chatbots | **Now appears eligible.** A May 2025 ruling in *Garcia* is in the record; queued for coding | Coding against the ruling itself (tier 1) |

## Jane Does v. SpaceXAI and Stability AI

A class action by five plaintiffs who allege that perpetrators used the
defendants' image models to create sexual images from photos of them taken
when they were minors, including about 7,000 images and videos generated with
Grok from one photograph. Claims reported include producing child sexual abuse
material, benefiting from sex trafficking ventures, negligence, defective
design and public nuisance. The complaint also alleges that a report to the
National Center for Missing and Exploited Children omitted the images and the
perpetrator's IP address. Outside the U.S., Ofcom opened a formal
investigation into X over Grok-generated sexual imagery in January 2026; F5 is
coded against U.S. law, so that investigation would not by itself make the
case eligible.

Why it matters to the coding scheme: F1 would be `generate`, a value no
published record yet holds, and F5 would test whether `safe harbor` applies to
content a platform's own model produced.

Sources: NPR, 9 July 2026,
<https://npr.org/2026/07/09/nx-s1-5885052/spacexai-stabilityai-deepfake-csam-class-action>;
Ofcom,
<https://www.ofcom.org.uk/online-safety/illegal-and-harmful-content/ofcom-launches-investigation-into-x-over-grok-sexualised-imagery>.

## Character.AI teen-harm suits

Suits by families alleging that Character.AI chatbots harmed minors, including
Megan Garcia's suit over the February 2024 death of her 14-year-old son. In
*Garcia* (M.D. Fla.), a ruling on 21 May 2025 largely denied the motion to
dismiss; as reported, the court declined at that stage to treat the chatbot's
output as protected speech and allowed product-liability claims to proceed.
Google and Character.AI later agreed to a mediated settlement in principle
(reported January 2026); terms were not disclosed.

Why it matters: the May 2025 ruling addresses whether a chatbot's output is a
product or protected speech, which bears on F5 for every `generate`
deployment. The ruling itself must be read before the case is coded.

Source: Dawn / AFP, 9 January 2026, <https://www.dawn.com/news/1965918>.
