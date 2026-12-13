# Specifying UI and UX in a text-based, spec-driven system

**How sources were read.** Most cited pages were fetched and read through an extraction model, not line by line. Marks: **[S]** = seen only in a search summary; **[R]** = recalled, not verified. Uncited judgements and all "Fit" verdicts are mine.

## Conclusion

No single established method covers purpose through quality. Model-based UI tried and stalled; what survives is small and textual. The best-supported combination is essential task statements, breadboard-style places and affordances, a domain-object view, an explicit state list, a few layout relations, design tokens, and WCAG as the quality floor.

Machines can check structure, reachability, states, some accessibility rules and gross layout faults; comprehension needs people. LLM stand-ins find candidate problems; they do not give evidence of success.

## 1. Task and interaction models

| Method | States / level | Artifact | Checkable | Failure mode | Fit |
|---|---|---|---|---|---|
| **ConcurTaskTrees / W3C task models** | Task hierarchy, temporal operators, pre/postconditions; above the UI. [W3C Note, 2014, off the Recommendation track](https://www.w3.org/TR/task-models/) | Tree, XML | Machine: well-formedness, reachability. Person: is it the real task? | Trees and operators are heavy | Borrow pre/postconditions and "then / or / any order"; skip the tree |
| **Cameleon / UsiXML** | [Task and domain → abstract UI → concrete UI → final UI](https://www.w3.org/TR/mbui-intro/) | Linked models | Machine: traceability between levels | See below | Use the levels as a filing rule, not a toolchain |
| **IFML** | [View containers, components, events, flows; excludes layout and look](https://en.wikipedia.org/wiki/Interaction_Flow_Modeling_Language) (secondary; OMG page refused access) | UML-family diagram | Machine: dangling flows | Diagram-first, tied to modelling tools | Its vocabulary fits lines; its notation does not |
| **Essential use cases** (Constantine/Lockwood) | [User intentions separated from system responsibilities](https://www.oopsla.org.splashcon.hosting.acm.org/2000/fp/tutorials/tut69.html) [S], technology-free | Two-column text; abstract prototypes | Browser: a scenario per case. Person: is it essential? | [Many designers prefer personas, scenarios and high-fidelity prototypes](https://en.wikipedia.org/wiki/Usage-centered_design) | **Strong**: already close to "When \<actor\> ..., the \<service\> shall ..." |
| **Story mapping** | [Activities → steps → details](https://www.nngroup.com/articles/user-story-mapping/) [S] | Board | Machine: every step has a story | Planning aid; says nothing of screens | Use only for ordering and coverage |
| **Screenplay** | [Tasks in business terms, composed of interface-specific interactions; questions retrieve state](https://serenity-js.org/handbook/design/screenplay-pattern/) | Test code | Browser: fully | Layers collapse if clicks leak into tasks | **Strong** as the binding layer under Gherkin |

**Why model-based UI stalled.** Myers, Hudson and Pausch (around 2000) report that the link from specification to result was hard to control, modelling languages raised the learning threshold, the range of interfaces was limited, and results were generally worse than hand-built ones ([paper](https://www.cs.cmu.edu/~amulet/papers/futureofhci.pdf)). LLMs may lower the learning cost, but not that gap. The lesson: **specify to check, not to generate.**

## 2. Object-centred: OOUX / ORCA

- **States:** [objects drawn from goals, their core content, metadata and nested objects, then a call-to-action inventory](https://alistapart.com/article/ooux-a-foundation-for-interaction-design/), all before screens. ORCA adds a [matrix of actions by role](https://www.infoq.com/podcasts/object-oriented-ux-sophia-prater/) [S].
- **Machine check:** every object, attribute and action shown exists in the domain model; every operation an actor may perform is offered somewhere or explicitly excluded.
- **Person:** does it match users' mental model?
- **Weakness:** I found no controlled evaluation, and a separate object map would duplicate the domain model.
- **Fit:** strong as a *projection*: "\<place\> shows \<object\> with \<attributes, in priority order\>". *Designing Connected Content* argues similarly from content modelling [R].

## 3. Lightweight notations

- **Breadboarding** states [places, affordances and connection lines, in words, without even deciding whether a place is a screen or a modal](https://basecamp.com/shapeup/1.3-chapter-04). Machine: orphan places, dead ends, reachability. Browser: each affordance is present and leads where stated. Gap: no states, priority or arrangement. **Best fit of all for lines.**
- **Fat-marker sketches** state rough arrangement. Nothing is machine-checkable, and [people get attached to an incidental layout element](https://basecamp.com/shapeup/1.3-chapter-04). Discussion only.
- **Wireflows** join [screen layouts to interaction arrows; good for dynamic pages, poor for many static ones](https://www.nngroup.com/articles/wireflows/). As pictures they diff badly; a breadboard plus generated screenshots could replace them.
- **Statecharts** are precise and executable. [SCXML is a 2015 W3C Recommendation](https://www.w3.org/TR/scxml/), and [XState generates shortest or simple paths that can drive browser tests](https://stately.ai/docs/xstate-graph). Uptake is limited by [unfamiliar style and overhead on small cases](https://statecharts.dev/) and a [belief that they are not needed until too late](https://statecharts.dev/faq/why-statecharts-are-not-used.html) [S]. Use transition lines only where behaviour is truly stateful, such as wizards.
- **UI stack:** [ideal, empty, error, partial, loading](https://www.scotthurff.com/posts/why-your-user-interface-is-awkward-youre-ignoring-the-ui-stack/). Machine: every data-bearing place answers all five or says "not applicable". Browser: force each state with a fixture. **Cheap and high-yield.**
- **Storybook:** a story is a [named export with args and an optional play function](https://storybook.js.org/docs/api/csf), and can serve [render, interaction, accessibility, visual and snapshot tests](https://storybook.js.org/docs/writing-tests). Being code tied to a component stack, it is the *evidence* for a state line, not the specification.

## 4. Checkable quality

- **Design tokens.** The DTCG format reached its [first stable version, 2025.10, in October 2025](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/) [S]. It is [JSON, with typed values and aliases; a Community Group report, not a W3C Standard nor on the standards track](https://www.designtokens.org/tr/2025.10/format/). Machine: schema, broken aliases, raw values bypassing tokens, contrast of declared pairs. Consistency, not good composition.
- **WCAG 2.2.** A [Recommendation whose criteria are written as testable statements](https://www.w3.org/TR/WCAG22/): contrast 4.5:1 (3:1 for large text), reflow at 320 CSS px, and [24×24 CSS px targets, with exceptions](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
- **ACT rules.** The [Rules Format 1.1 became a Recommendation in February 2026](https://www.w3.org/news/2026/accessibility-conformance-testing-act-rules-format-1-1-is-now-a-w3c-recommendation/) [S]. [A pass still needs human verification](https://www.w3.org/WAI/standards-guidelines/act/rules/about).
- **Coverage of automated checks is contradictory.** Deque, axe-core's vendor, reports [57% of issues by volume, yet only 16 of 50 criteria](https://www.deque.com/automated-accessibility-coverage-report/) [S]. A 2017 UK government test on an artificial page found the [best tool caught 37%, or 41% with manual prompts, and 29% of barriers were missed by all ten](https://accessibility.blog.gov.uk/2017/02/24/what-we-found-when-we-tested-tools-on-the-worlds-least-accessible-webpage/). The denominators differ; a clean run is a floor, not proof.
- **ARIA snapshots.** [YAML of roles, names and states, with partial and regex matching; order matters](https://playwright.dev/docs/aria-snapshots). The best bridge from text to browser, but blind to overlap, clipping and emphasis. Auto-updated snapshots ratify whatever was built; derive them from specification lines.
- **Visual regression.** Detects change, not quality, and needs an approved baseline. [Rendering varies with OS, hardware and headless mode](https://playwright.dev/docs/test-snapshots), so pin the environment and [mask volatile regions](https://playwright.dev/docs/api/class-pageassertions).
- **Layout assertions.** Galen wrote them as text: [`left-of caption 10 to 15px`, `inside header`](https://www.smashingmagazine.com/2016/06/the-art-of-layout-testing-with-galen-framework/). Excess detail yields false positives (same article). Its [last release was March 2019](https://api.github.com/repos/galenframework/galen/releases?per_page=3). Borrow the relations, over browser bounding boxes.
- **Faults needing no specification.** ReDeCheck compares a page with itself across widths, finding [33 distinct failures in 16 of 26 production pages](https://www.cs.allegheny.edu/sites/gkapfham/research/papers/Walsh2017) [S]. Make overflow and collision checks standing rules, not authored lines.
- **Usability measures.** ISO 9241-11 frames usability as [effectiveness, efficiency and satisfaction, for specified users, goals and contexts](https://www.iso.org/standard/63500.html) [S]; 9241-210 covers the human-centred process [R]. Task success and time fit lines. SUS averages [about 68](https://measuringu.com/?p=170) [S] but [cannot say what is wrong, and 68 is not a pass mark](https://www.bentley.edu/centers/user-experience-center/what-every-client-should-know-about-sus-scores).
- **How many participants.** NN/g: [5 for qualitative finding, at least 20 for quantitative, about 3–4 per distinct group](https://www.nngroup.com/articles/how-many-test-users/). Contested: Faulkner's resampling found sets of five averaged [85% of problems but fell as low as 55%](https://pubmed.ncbi.nlm.nih.gov/14587545/) [S]. Evaluators disagree too: in one study [only 20% of 93 problems were found by all four evaluators](https://test01.ku.dk/:obvius/pureproxy/3974268/en/publications/the-evaluator-effect-in-usability-tests) [S].

## 5. AI agents, 2025–2026

- **DESIGN.md** (Google Labs). [Token front matter plus prose on look, layout, motion, voice and components; no sections for screens or flows](https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md). The [CLI lints broken references, contrast and structure, diffs versions, and exports DTCG; status alpha](https://raw.githubusercontent.com/google-labs-code/design.md/main/README.md). **Look only.**
- **Spec Kit.** Its [specification template has user stories, requirements and measurable success criteria, but nothing on UI, states or accessibility](https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md). Its optional [UX checklist tests requirement wording](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/checklist.md), not the rendered result. Worth copying.
- **Kiro.** [EARS requirements](https://kiro.dev/docs/specs/concepts) [S]; its design file is [technical architecture, and the page mentions no UI, mockups or accessibility](https://kiro.dev/docs/specs/feature-specs/).
- **Browser verification.** Practice guides have agents [comparing screenshots with supplied mockups](https://buildermethods.com/agent-os/visuals) [S]; I found no evaluations.

**Do synthetic users agree with real ones?** Partly, and the direction of error matters:

| Study | Result |
|---|---|
| [Cognitive walkthrough](https://arxiv.org/html/2512.03568v1), 10 people | Humans completed 88%, GPT-4 100%, with shorter paths. Failure points: 7.5 per person against 0.6 per run. Prompting with context improved prediction |
| [Heuristic evaluation, two apps](https://arxiv.org/html/2507.02306v1) | GPT-4 found 73–77% of a master list; five experts pooled, 57–63%. It found at most half of cross-screen issues and raised many non-issues. The benchmark is expert opinion |
| [29 preference tests, n = 2,073](https://arxiv.org/abs/2605.18311) | Significant, systematic discrepancies under every persona and model manipulation |
| [UI judging](https://arxiv.org/html/2510.08783v1) | Pairwise agreement at most about 60%; ease of use near chance |
| [Retail case study, 150 people](https://ceur-ws.org/Vol-4249/paper2.pdf) | "High" thematic alignment; company authors, one feature, no agreement statistic in the excerpts read |
| [UXAgent](https://arxiv.org/html/2504.09407v3) | No comparison with real participants; researchers rated it helpful but not a replacement |

NN/g likewise finds synthetic users [too favourable and shallow; use them for hypotheses](https://www.nngroup.com/articles/synthetic-users/). Human taste is noisy too: 20 designers agreed at only [α = 0.25](https://arxiv.org/html/2511.20513v1). Most of these are preprints on older models; results may not transfer.

**Consequence:** investigate a stand-in's *failure*; its *success* proves little.

## 6. Synthesis: seven kinds of statement

Sample wording is mine, untested.

| Kind | Form (source) | Example | Best check |
|---|---|---|---|
| **1. Purpose** | One place, one actor, one job (usage-centred design) | "The *order list* is where a *clerk* finds orders needing action." | Machine: every place names a declared job; every job with a UI has a place. Person: is it the right job? |
| **2. Task** | Essential use case in EARS form, with a measurable outcome (ISO 9241-11) | "From the *order list*, a *clerk* can release a held order." | Browser: scenario through Screenplay tasks. Stand-in, then people: unaided success |
| **3. Content and actions** | Projection of the domain model (OOUX); affordances and links (breadboard) | "The *order list* shows each *order*'s *status*." / "*Release* leads to *order detail*." | Machine: vocabulary, reachability. Browser: partial ARIA snapshot |
| **4. States** | UI stack, one line per state; statechart transitions only when needed | "While no order is held, the *order list* shall say so and offer *all orders*." | Machine: none of the five unanswered. Browser: fixture per state |
| **5. Arrangement** | Priority and relation, no pixels (Galen-like) | "*Status* comes before *age*." / "At 320 px, *release* is visible without scrolling." | Browser: bounding boxes at fixed widths |
| **6. Look** | Product-wide tokens with short rationale (DTCG; DESIGN.md layout) | "Danger colour is used only for irreversible actions." | Machine: token lint, no raw values. Reviewer: the prose rules |
| **7. Quality** | Standing rules once per product, plus per-task measures | "Every place meets WCAG 2.2 AA." / "A clerk releases an order unaided within one minute." | axe, overflow and collision checks in every state; people for the rest |

Kinds 1–5 belong to a place; 6 and most of 7 are product-wide. State lines already fit EARS ("While ..."). Purpose, content and arrangement are declarative and need their own sentence forms.

**Suggested order of checks:** specification lint → scenarios → state fixtures with ARIA, axe and geometry → screenshots read by a fresh reviewer against the lines → stand-in task attempt, given the goal but not the route → occasional real participants. The reviewer answers narrow questions tied to a line, not "is this good?".

**Leave out:** task trees, abstract/concrete UI models, normative wireframes, pixel positions, SUS as a gate, persona opinion scores.

## 7. Where evidence is weak

- No study I found compares UI specification forms for AI-agent builders. The synthesis is inference.
- Breadboarding, OOUX and the UI stack rest on practitioner testimony.
- Arrangement is the least supported: the one dedicated text language surveyed looks dormant. Start with a handful of relations per place.
- Emphasis, comprehension and trust have no reliable automatic check I found. Record them as "needs a person", not as passed.
- Terminal interfaces were not searched.
