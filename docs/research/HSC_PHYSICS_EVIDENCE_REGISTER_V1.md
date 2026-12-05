# HSC Physics evidence register v1

Prepared 4 Dec 2026 (Asia/Dhaka) on branch `docs/hsc-physics-evidence-register`, base `main` commit `5d4d198`. Status: **desk-research evidence register and critique of the existing provisional concept map**. It is not teacher approval, an accepted curriculum decision, a content release or evidence about Bangladeshi learners. **No qualified Physics teacher has reviewed this register or any document it critiques.**

This register adds evidence and review findings. It does not edit the [curriculum research and eight-node map](HSC_PHYSICS_CURRICULUM_RESEARCH.md), the [misconception taxonomy](MECHANICS_MISCONCEPTION_TAXONOMY_V1.md), the [assessment item specification](ASSESSMENT_ITEM_SPECIFICATION_V1.md), the [assessment blueprint](MECHANICS_ASSESSMENT_BLUEPRINT_V1.md) or the [synthetic benchmark](SYNTHETIC_DIAGNOSTIC_BENCHMARK_V1.md). Problems found in those files are recorded as findings with recommended dispositions for their owners and a qualified reviewer to accept, change or reject.

## 1. Evidence labels, identifiers and method

### Labels

This register reuses the labels from the curriculum research:

- **Officially verified:** checked on 4 Dec 2026 against an NCTB or education-board document listed in section 2. It covers only what that document shows, such as chapter structure, outcome numbering or whether a topic is present.
- **Secondary-source supported:** supported by a non-official source in section 2.2 whose bibliographic details were confirmed on 4 Dec 2026. Every research source here comes from outside Bangladesh, so this label always carries the qualifier **(transferred; non-Bangladesh)**. That evidence says a difficulty has been reported somewhere. It says nothing about how common the difficulty is among Bangladesh HSC students.
- **Proposed interpretation:** an educational decomposition, edge, finding, disposition or assessment idea written by the author of this register for review.
- **Teacher review required:** a qualified Physics teacher must check the item before it is used.
- **Unresolved:** evidence or a review is missing. See section 9.

The Phase 0 label **Verified repository fact** is also used, but only for checks against files in this repository.

### Local identifiers

The IDs below are new and belong only to this register. They are not content-model identifiers.

- `EVR-F01`…: findings about the existing map.
- `EVR-C01`…: candidate concepts.
- `EVR-UV01`…: unverified areas.
- `R1`…: research sources.

Existing IDs are reused unchanged: nodes `P1`–`P4` and `T1`–`T4`, taxonomy IDs `MEC-*`, sources `S1`–`S7` and blueprint placeholders `LO-*`.

### Method used on 4 Dec 2026

1. All seven S1–S7 URLs were requested over direct HTTP. Each returned HTTP 200.
2. The S2, S3, S4 and S7 PDFs were downloaded to a temporary location outside the repository and rendered to images with PyMuPDF. PyMuPDF ran in a throwaway `uv` environment and was not added to the project.
3. The **rendered Bangla pages were read visually**. The rendering avoids the legacy-font text-extraction problem recorded on 18 Nov. Outcome numbering, period counts and topic presence were read from the rendered pages.
4. English glosses below are paraphrases by the author of this register, who is an AI research agent and not a qualified bilingual reviewer. They are not official translations. **Teacher review required** applies to all wording.
5. S1 and S5 HTML was inspected for links and table rows.
6. Research bibliographic details were confirmed through the Crossref DOI registry (`api.crossref.org/works/<DOI>`). Abstracts were read from Crossref where it supplies them, otherwise from the publisher or PhysPort page. Claims below go no further than those abstracts or pages, because full texts were not read.
7. Searches covered public topics only: Bangladesh HSC or physics misconception studies, and Force Concept Inventory use in Bangladesh.

## 2. Source register

### 2.1 Official sources S1–S7, re-checked 4 Dec 2026

These sources are carried over from the [curriculum research](HSC_PHYSICS_CURRICULUM_RESEARCH.md#source-register), where their full URLs appear. Each was re-checked in this session.

| ID | Re-check result (4 Dec 2026) | What was verified this session | Change from the 18 Nov record |
| --- | --- | --- | --- |
| S1 NCTB higher-secondary curriculum index | HTTP 200, HTML | The page has a download entry labelled পদার্থবিদ্যা (Physics) whose `href` is exactly the S2 URL | None. It confirms the link only, not exam applicability |
| S2 National Curriculum 2012, Physics XI–XII (NCTB) | HTTP 200, PDF, 52 pages; SHA-256 `4bab4adf…d94fa0d` | Rendered cover reads জাতীয় শিক্ষাক্রম ২০১২ / পদার্থবিজ্ঞান / একাদশ ও দ্বাদশ শ্রেণি / NCTB. The chapter and period table is on viewer p.27 (printed 26). First-paper curriculum grids are on viewer pp.29–34 (printed 28–33); the rest of the first-paper chapters are on later pages and were not reopened. Chapter 1–6 outcomes were read from rendered pages (section 3). PDF metadata gives modification date 12 Jul 2015 (Nitro Pro 8) | Upgraded: the outcome text of chapters 1–6 is now readable from rendered pages, while text extraction is still garbled. The metadata date does not settle the curriculum's publication or revision date. It does weigh against the "2022" search summary noted on 18 Nov |
| S3 Jashore Board HSC 2026 syllabus notice | HTTP 200, PDF, 1 page | Memo উমা/পনি/০৮/১৩৭ dated 21-12-2025. It cites an NCTB letter of 04-12-2025. It says the 2025 HSC used NCTB's rearranged syllabus, and that 2026 irregular/improvement candidates follow that 2025 rearranged syllabus. Regular 2026 candidates sit the NCTB full syllabus in all subjects, with full time and full marks | Content confirmed as recorded |
| S4 NCTB full-syllabus directive (Dhaka Board host) | HTTP 200, PDF, 1 scanned page | The rendered scan is readable. NCTB memo …০০৬৮.০২.১৮ dated 23 Jun 2025 (৯ আষাঢ় ১৪৩২). Students admitted to class XI in the 2024–25 session began classes in the second week of Aug 2024 and sit HSC/Alim/equivalent in May–June 2026. That exam follows NCTB's full syllabus, with full time and full marks | Upgraded: the gist is now read from the rendered scan. It was previously not transcribed |
| S5 NCTB higher-secondary textbooks 2025–26 | HTTP 200, HTML | The page footer says it was last updated 7 May 2026. Its table lists five rows: সাহিত্যপাঠ, সহপাঠ, English for Today, ICT, and ICT (English version). No Physics book is listed | Confirmed |
| S6 Dhaka Board HSC Corner | HTTP 200, but the server returned a bot-verification challenge page | **Content not re-checked.** The challenge was not bypassed | Downgraded to "reachable, content not verified on 4 Dec" |
| S7 NCTB textbook manuscript call | HTTP 200, PDF, 1 scanned page | Rendered and read. NCTB notice; the date field is partly handwritten and reads **২৪/০২/২০২৬**, and the signature is annotated 23.02.2026 (see EVR-UV03). It invites authors and publishers to submit **Bangla- and English-version** manuscripts of 1st- and 2nd-paper XI–XII textbooks for approval, per "পরিমার্জিত শিক্ষাক্রম ২০১২" (revised curriculum 2012). Approval runs for **three years from the 2026–27 session**. The subject list includes পদার্থবিজ্ঞান (১ম ও ২য় পত্র). The submission deadline is 31/03/2026. Approval may be cancelled if a revised new curriculum is implemented | Upgraded from "content verification incomplete". See EVR-F22 |

### 2.2 Research sources (all Secondary-source supported; transferred, non-Bangladesh)

Crossref confirmed the bibliographic details of every source below on 4 Dec 2026. "Claim used" is limited to what the abstract or page shown says. The full papers were not read, so their methods, samples and limitations were checked only as far as the abstracts state them.

| ID | Reference (verified) | Verified via | Claim used in this register | Population/limits from the abstract |
| --- | --- | --- | --- | --- |
| R1 | Hestenes, D., Wells, M., & Swackhamer, G. (1992). Force concept inventory. *The Physics Teacher*, 30(3), 141–158. doi:10.1119/1.2343497 | Crossref metadata (no abstract). Instrument description from R13 | A published multiple-choice force concept instrument exists that uses everyday language and common-sense distractors | No abstract read. Instrument content and access terms were not reviewed |
| R2 | Halloun, I. A., & Hestenes, D. (1985). Common sense concepts about motion. *American Journal of Physics*, 53(11), 1056–1065. doi:10.1119/1.14031 | Crossref abstract | College students' common-sense beliefs about motion and its causes were surveyed, and a taxonomy of concepts that conflict with Newtonian theory was developed | College students; country and sample are not stated in the abstract |
| R3 | Clement, J. (1982). Students' preconceptions in introductory mechanics. *American Journal of Physics*, 50(1), 66–71. doi:10.1119/1.12989 | Crossref abstract | Written tests and videotaped interviews found that many physics students hold a stable alternative view of the force–acceleration relationship. It is resistant to change and makes Newton's first and second laws hard to understand fully | Physics students; level and country are not stated in the abstract |
| R4 | McDermott, L. C., Rosenquist, M. L., & van Zee, E. H. (1987). Student difficulties in connecting graphs and physics: Examples from kinematics. *American Journal of Physics*, 55(6), 503–513. doi:10.1119/1.15104 | Crossref abstract | Kinematics graph errors fall into two categories: connecting graphs to physical concepts and connecting graphs to the real world. Later testing found the errors in other populations as well | Several hundred university students in a preparatory course, studied over several years |
| R5 | Beichner, R. J. (1994). Testing student interpretation of kinematics graphs. *American Journal of Physics*, 62(8), 750–762. doi:10.1119/1.17449 | Crossref abstract | Reported difficulties: reading graphs as pictures, **slope/height confusion**, finding slopes of lines that do not pass through the origin, and interpreting area under graphs. The test is included in the article | 895 high-school and college students |
| R6 | Thornton, R. K., & Sokoloff, D. R. (1998). Assessing student learning of Newton's laws: The Force and Motion Conceptual Evaluation… *American Journal of Physics*, 66(4), 338–352. doi:10.1119/1.18863 | Crossref abstract | A research-based multiple-choice assessment of Newton's laws, with validity evidence for a subset of questions | Course-level evaluation; the abstract does not give a population |
| R7 | Trowbridge, D. E., & McDermott, L. C. (1980). Investigation of student understanding of the concept of velocity in one dimension. *American Journal of Physics*, 48(12), 1020–1028. doi:10.1119/1.12298 | Crossref abstract | When comparing velocities of two simultaneous motions, nearly every failure traced to using a **position criterion** to judge relative velocity | University of Washington introductory students; demonstration interviews |
| R8 | Trowbridge, D. E., & McDermott, L. C. (1981). Investigation of student understanding of the concept of acceleration in one dimension. *American Journal of Physics*, 49(3), 242–253. doi:10.1119/1.12525 | Crossref abstract | Failures to compare accelerations of simultaneous motions, read as the ratio Δv/Δt, came from several identified conceptual difficulties | University of Washington; interviews. The specific difficulties are not listed in the abstract |
| R9 | Nguyen, N.-L., & Meltzer, D. E. (2003). Initial understanding of vector concepts among students in introductory physics courses. *American Journal of Physics*, 71(6), 630–638. doi:10.1119/1.1571831 | Crossref abstract | Difficulties with vector addition, magnitude and direction in graphical problems. More than a quarter of second-semester calculus-based students, and more than half of algebra-based students, could not perform **two-dimensional** vector addition | 2031 Iowa State students, 2000/01 |
| R10 | Brown, D. E. (1989). Students' concept of force: the importance of understanding Newton's third law. *Physics Education*, 24(6), 353–358. doi:10.1088/0031-9120/24/6/007 | Crossref metadata; abstract from IOP article page | The abstract reports a naive student view of **force as a property of objects** and suggests more emphasis on Newton's third law as showing that forces are relational | Population is not stated in the abstract as shown |
| R11 | Treagust, D. F. (1988). Development and use of diagnostic tests to evaluate students' misconceptions in science. *International Journal of Science Education*, 10(2), 159–169. doi:10.1080/0950069880100204 | Crossref metadata only (no abstract) | Cited only as a bibliographically verified source on diagnostic-test development. **No content claim is made**, including about specific test formats | Content not read |
| R12 | Naylor, W., Tahir, R., Cornell, A. S., & Qiu, X. (2026). The Force Concept Inventory across continents: Testing Q-matrix transferability and cross-cultural differences in mechanics reasoning. arXiv:2609.12869 (v2, 18 Sep 2026). **Preprint, not peer reviewed** | arXiv abstract page | In US (LASSO, about 4,750) and South African (University of Johannesburg, 1,016) cohorts, 14 of 30 FCI items showed high differential item functioning, clustered in force-dynamics and contact-force reasoning | Does not include Bangladesh or South Asia. Used only to caution against assuming that results transfer between populations |
| R13 | PhysPort assessment page for the FCI, https://www.physport.org/assessments/assessment.cfm?A=FCI (accessed 4 Dec 2026) | Page read | The FCI targets basic Newtonian concepts using everyday language and common-sense distractors. Multiple choice, pre/post, about 30 minutes. Intended for introductory college and high school. 29 items in the 1992 version, 30 in v95 | Descriptive page; not peer-reviewed evidence |

### 2.3 Leads seen but not verified (do not cite)

- An item in the AIUB DSpace repository surfaced in a search result about Bangladesh physics students (`dspace.aiub.edu/jspui/handle/123456789/1847`). The page did not respond within 30 s, so its title, authors and content are **unverified**.
- A search-engine summary mentioned a 2019 *Bangladesh Journal of Physics* questionnaire study of undergraduates' views on physics teaching up to the higher-secondary level. It was **not opened**, and its bibliographic details are unverified. Even if confirmed, it would be about perceptions of teaching, not about mechanics misconceptions.
- Search summaries mentioned Moroccan and Indonesian high-school force-and-motion studies using the FCI or tiered diagnostic tests. They were **not opened**.
- Other widely discussed physics-education works were not looked up in this session and are therefore not cited. These include work on the "initial knowledge state" of students, learning-gain comparisons across courses, and research on Newton's third-law reasoning other than R10. A later task may verify and add them.

**Search result:** this session found **no peer-reviewed study of force-and-motion misconceptions among Bangladeshi HSC students**. The search was limited, so this does not show that none exist (EVR-UV11).

## 3. Chapter-wise curriculum verification (S2, first paper)

**Officially verified (S2 viewer p.27, printed 26):** the first-paper chapter order and the period counts. The total is 140 periods.

| Ch. | Title (rendered) | English gloss | Periods |
| --- | --- | --- | --- |
| 1 | ভৌতজগত ও পরিমাপ | Physical world and measurement | 16 |
| 2 | ভেক্টর | Vectors | 10 |
| 3 | গতিবিদ্যা | Kinematics | 10 |
| 4 | নিউটনিয়ান বলবিদ্যা | Newtonian mechanics | 22 |
| 5 | কাজ, ক্ষমতা ও শক্তি | Work, power and energy | 12 |
| 6 | মহাকর্ষ ও অভিকর্ষ | Gravitation and gravity | 15 |
| 7 | পদার্থের গাঠনিক ধর্ম | Structural properties of matter | 16 |
| 8 | পর্যাবৃত্তিক গতি | Periodic motion | 12 |
| 9 | তরঙ্গ | Waves | 14 |
| 10 | আদর্শ গ্যাস ও গ্যাসের গতিতত্ত্ব | Ideal gas and kinetic theory of gases | 13 |

The chapter 5 heading on viewer p.33 orders its title differently (কাজ, শক্তি ও ক্ষমতা). This is cosmetic.

Chapters 3 and 4, the core of the slice, have 32 of the 140 periods. Period counts describe planned teaching time, not exam weight.

### 3.1 Outcomes read from rendered pages

The outcome numbers and topic presence below are **Officially verified**. The gloss wording is **Proposed interpretation · Teacher review required**.

**Chapter 1 (heading on viewer p.29; outcomes on viewer p.30, printed 29), 11 outcomes:**

1. Nature of the physical world.
2. Scope and contributions of physics.
3. Meaning of concept, law, principle, postulate, hypothesis and theory.
4. Relation of physics to other fields.
5. Cause–effect relations of space, time, mass and phenomena.
6. **Relate fundamental and derived units** (মৌলিক ও লব্ধ একক).
7. Principles of measurement.
8. Evolution and importance of observation and experiment.
9. **Explain measurement error.** The content lists instrumental, observational, random and systematic error.
10. Techniques for finding the most accurate value of a measured quantity.
11. Practicals: spherometer, and mass by the oscillation method.

Dimensional analysis or dimensional consistency is **not named** in the chapter 1 outcomes or content on viewer pp.29–30.

**Chapter 2 (viewer p.31, printed 30), 10 outcomes:**

1. Properties of vectors.
2. Express physical quantities as vectors.
3. Special vectors: unit, null, position and displacement.
4. Geometric addition rules.
5. Addition and subtraction using perpendicular components (লম্বাংশ).
6. Resolve a vector in 3-D rectangular coordinates.
7. Scalar and vector products.
8. Use and importance of calculus in physics.
9. Vector calculus.
10. Vector operators: gradient, divergence and curl.

Both column headers on this page read শিখনফল. The second is presumably meant to be বিষয়বস্তু (content), which suggests a typesetting slip.

**Chapter 3 (viewer p.31), 6 outcomes:**

1. **Concept of inertial frame (জড় কাঠামো)**. The content lists absolute and relative motion.
2. **Elementary concepts of differentiation and integration in describing motion.**
3. **Analyse position–time and velocity–time graphs.** The English parenthetical appears on the page.
4. Projectile motion.
5. Laws of falling bodies.
6. Uniform circular motion.

No outcome separately names displacement, velocity or acceleration definitions, or the constant-acceleration equations.

**Chapter 4 (viewer p.32, printed 31), 19 outcomes:**

1. **Intuitive concept of force.** The English parenthetical appears on the page.
2. **Analyse Newton's second law using calculus.**
3. **Inter-relationship of Newton's laws of motion.**
4. **Use of Newton's laws.** The content gives four application contexts: a horse-drawn cart (ঘোড়ার গাড়ি), towing a boat by rope (নৌকার গুনটানা), firing a gun bullet, and a space mission.
5. Limitations of Newton's laws.
6. Concept of force, field and field intensity.
7. Conservation of linear momentum.
8. Verify conservation of momentum in all situations.
9. **Relation of Newton's third law to conservation of momentum.**
10. Moment of inertia and angular momentum.
11. Angular-momentum quantities.
12. Torque.
13. Relations among torque, moment of inertia and angular acceleration.
14. Practical: moment of inertia of a flywheel.
15. Conservation of angular momentum as a universal law.
16. Centripetal and centrifugal forces.
17. Need for banking roads.
18. Elastic and inelastic collisions.
19. One-dimensional elastic collision problems.

The following are **not named** in the chapter 4 outcomes or content: friction, mass versus weight, normal or contact forces as such, and free-body diagrams.

**Chapter 5 (viewer p.33), 11 outcomes:**

1. The general concept of work and energy.
2. Vector relation of work to force and displacement.
3. Work by constant and variable forces.
4. Work against elastic and gravitational forces.
5. Kinetic-energy expression and problem solving.
6. Potential-energy expression and problem solving.
7. Practical: potential energy of a spring.
8. Energy conservation.
9. Power, force and velocity.
10. Conservative and non-conservative forces.
11. Efficiency.

**Chapter 6 (viewer p.34, printed 33), 11 outcomes:**

1. Galileo's laws of falling bodies.
2. Verifying them with a marble on an inclined plane.
3. Kepler's laws.
4. Deriving Kepler's laws from Newton's.
5. Relation between G and g.
6. Applying the law of gravitation.
7. Gravitational force, field intensity and potential.
8. Causes of variation in g.
9. Centre of gravity.
10. Escape velocity.
11. Uses of gravitation.

**Chapters 7–10:** only the chapter-level titles and periods were re-checked. Their outcome pages were not reopened in this session, so the repository's anchors for them are carried over **unchecked**.

### 3.2 Node-anchor verification

The table compares each node's anchor in the curriculum research with the outcome text read above.

| Node | Repository anchor | What the cited outcome actually covers | Match | Finding |
| --- | --- | --- | --- | --- |
| P1 Units and quantities | ch.1 o.6 (viewer p.30) | Relating fundamental and derived units | **Partial/weak.** P1 tests whether a quantity stays the same when relabelled in equivalent units (cm vs m), which is not what o.6 asks | EVR-F01 |
| P2 Directed quantities | ch.2 o.1–5 (p.31) | Vector properties, special vectors, geometric addition, component addition and subtraction | **Partial.** The 1-D signed-sum subset is a proposed simplification. The official outcomes are 2-D/3-D and geometric | EVR-F18 |
| P3 Motion quantities | ch.3 o.2–3 (p.31) | o.2 is calculus-based; o.3 is graph analysis | **Partial.** No outcome names the qualitative distinction between position, velocity and velocity change | EVR-F04 |
| P4 Motion graphs | ch.3 o.3 (p.31) | Analyse x–t and v–t graphs | **Direct** | EVR-F06 (coverage) |
| T1 Object and interactions | ch.4 o.1, 4 (p.32) | Intuitive concept of force; use of Newton's laws | **Partial.** Free-body or interaction inventories are a proposed representation | EVR-F10 |
| T2 Resultant and inertia | ch.4 o.3–4 (p.32) | Inter-relationship of Newton's laws; their use | **Partial.** The related ch.3 o.1 (inertial frame) and ch.4 o.1 and o.5 are not cited | EVR-F03, EVR-F09 |
| T3 Force and acceleration | ch.4 o.2, 4 (p.32) | The second law via calculus; use of the laws | **Partial.** Already recorded as constant-mass, non-calculus. Confirmed | EVR-F19 |
| T4 Interaction pairs | ch.4 o.3–4, 9 (p.32) | o.9 is chiefly about momentum conservation | **Partial.** o.3–4 carry the anchor; o.9 is mostly excluded content | EVR-F13 |

**Verified repository fact:** the page numbers cited in the curriculum research and the blueprint for P1–T4 are correct for S2. Viewer p.30 is printed 29, p.31 is printed 30, and p.32 is printed 31. The calculus outcomes the repository cites (ch.2 o.8–10, ch.3 o.2, ch.4 o.2) are confirmed.

## 4. Concept and prerequisite mapping

### 4.1 Edge review

The existing edges are P1→P2→P3→P4, P2→T1, P3/P4/T1→T2, T2→T3 and T1/T2→T4. All entries in this table are **Proposed interpretation · Teacher review required**.

| Edge | Rationale given in the repository | Review | Recommended disposition |
| --- | --- | --- | --- |
| P1 → P2 | Sequencing chain | Reasoning about signs and directions does not depend on unit-relabel invariance. P1 gates numerical items rather than directed-quantity concepts | **Reclassify:** make P1 a cross-cutting gate for numerical items in P3 and T3, and keep the original edge as "weak/sequencing only" (EVR-F02) |
| P2 → P3 | Signed components for velocity | Sound | Retain |
| P3 → P4 | Graph reading needs the quantity distinctions | Sound | Retain |
| P2 → T1 | Force arrows have direction | Sound, but T1 also relies on the intuitive force concept (ch.4 o.1), which no node covers | Retain. Name ch.4 o.1 in T1's anchor |
| P3 → T2 | Velocity vs velocity change | Sound | Retain |
| P4 → T2 | Graph-based motion recognition | Needed only when a T2 item uses a graph. It is a format dependency, not a conceptual one | **Annotate as format-conditional** (EVR-F16) |
| T1 → T2 | Inventory before resultant | Sound | Retain |
| T2 → T3 | Zero vs nonzero resultant before proportional reasoning | Sound. The node table lists P1–P4, T1 and T2 as T3 prerequisites, and the edge list is their transitive reduction, but this is not stated | **Document the transitive reduction** (EVR-F17) |
| T1 → T4 | Inventories per body | Sound | Retain |
| T2 → T4 | Balanced forces on one body vs a pair on two bodies | Needed for MEC-T4-002 (pair vs balance). Not needed to judge pair magnitudes (MEC-T4-001) | **Narrow the edge to the pair-vs-balance objective, or split T4** (EVR-F12) |
| *(missing)* T3 → T4 | none | MEC-T4-001's scientific statement and its transfer task invoke unequal accelerations under equal paired forces, which requires a ∝ 1/m (T3) | **Add the edge, or forbid acceleration claims in T4 items** (EVR-F11) |
| *(missing)* frame of reference → T2/T3 | none | The taxonomy limits items to "an explicitly stated inertial frame", but no node or check covers ch.3 o.1 | **Candidate** EVR-C01 (EVR-F03) |
| *(missing)* constant-acceleration relation → T3 | none | MEC-T3-001's contrast ("same constant resultant over the same interval") requires Δv = aΔt | **Candidate** EVR-C02 (EVR-F05) |

### 4.2 Candidate concepts (not added to the map)

All rows are **Proposed interpretation · Teacher review required**. Each is a candidate for a reviewer to accept, merge into an existing node or reject.

| ID | Candidate concept | Official anchor | Why it matters | Suggested placement |
| --- | --- | --- | --- | --- |
| EVR-C01 | Frame of reference, inertial frame, relative velocity | ch.3 o.1 (verified) | T2 and T3 rely on inertial-frame idealizations. Newton's first law is frame-dependent | A new prerequisite check, or an explicit item-level assumption with no node |
| EVR-C02 | Uniform acceleration: Δv = aΔt, and the qualitative meaning of "equal change per equal time" | Not named as an outcome. Implicit in ch.3 o.2–3 and o.5 (unverified in the textbook) | Needed by MEC-T3-001 contrasts and by any T3 numerical item | Fold into P3, or add as P3b |
| EVR-C03 | Mass as a measure of inertia; mass vs weight | Not named in ch.4 (verified absence on p.32) | T3-002 assumes a mass concept. Horizontal-only items still involve bodies that have weight | Item-level check, or part of T2's "inertia" |
| EVR-C04 | Position–time graph reading (slope = velocity) and graph-as-picture | ch.3 o.3 (verified) | LO-P4-01 includes x–t, but the taxonomy covers only v–t height/slope. R5 reports graph-as-picture errors | Taxonomy v2 candidate under P4 |
| EVR-C05 | Area under a v–t graph as displacement | ch.3 o.3 presumably; textbook coverage unverified | R5 reports area-interpretation difficulty. The slice's exclusion of "area integration" is stated only in the blueprint | An explicit include/exclude decision |
| EVR-C06 | 2-D vector addition and resolution | ch.2 o.4–6 (verified) | R9 documents 2-D difficulty. P2 is deliberately 1-D | Later slice, labelled as excluded |
| EVR-C07 | Friction and resistive forces | Not named in ch.4 (verified absence on p.32). Elsewhere unverified | MEC-T2-001's proposed origin cites resistive environments. Official contexts (EVR-F14) imply friction | Teacher and textbook decision |

## 5. Findings register on the existing curriculum and concept map

Every finding is **Proposed interpretation · Teacher review required · status Open**. "Owner" means the reviewer or editor of the cited document. No file was changed.

| ID | Type | Finding | Evidence | Recommended disposition | Severity |
| --- | --- | --- | --- | --- | --- |
| EVR-F01 | Anchor / ambiguous objective | P1's objective (unit-relabel invariance) and LO-P1-01 do not match ch.1 o.6 (fundamental/derived unit relations). The research domain table lists "dimensional consistency" as a ch.1 concept, but it is not named on viewer pp.29–30 | S2 viewer p.30 | Label P1's anchor as **partial**. Either reframe P1 around derived-unit relations (e.g. N = kg·m·s⁻²), which directly serves T3 numerical items, or record P1 as a probable pre-HSC check (EVR-UV10). Remove or qualify "dimensional consistency" | Medium |
| EVR-F02 | Questionable edge | P1 → P2 has no conceptual dependency | Section 4.1 | Reclassify as a cross-cutting numerical gate. Retain the rejected edge with its reason | Low |
| EVR-F03 | Missing concept / anchor | The inertial frame (ch.3 o.1) is not represented, although the T2 and T3 wording relies on it. T2's anchor omits ch.4 o.1 (intuitive concept of force) and o.5 (limitations) | S2 viewer pp.31–32 | Add EVR-C01 as a node or an explicit item assumption. Add ch.3 o.1 and ch.4 o.1 as related anchors for T2 | Medium |
| EVR-F04 | Anchor | P3 is anchored to ch.3 o.2, which is about calculus concepts. The qualitative distinctions P3 targets are not separately named | S2 viewer p.31 | Label the anchor "partial: qualitative subset of o.2". Check the approved textbook (EVR-UV09) | Low |
| EVR-F05 | Missing concept / exclusion gap | No node covers constant-acceleration relations, but T3 contrasts need them. Laws of falling bodies (ch.3 o.5, ch.6 o.1) are missing from the explicit exclusion list, which names only projectile and circular motion | S2 viewer pp.31, 34. Repository exclusions | Add EVR-C02, or restrict T3 to comparing accelerations. Add vertical free fall to the explicit exclusions | Medium |
| EVR-F06 | Missing coverage | P4's taxonomy covers only v–t height/slope. Graph-as-picture, x–t slope, slopes not through the origin and area under the graph have no taxonomy candidate | R5 (transferred). LO-P4-01 | Taxonomy v2 candidates (EVR-C04, C05). Decide whether area is in or out | Medium |
| EVR-F07 | Missing misconception candidate | P3 has no candidate for using a position criterion to judge velocity (same position taken as same velocity) | R7 (transferred) | Taxonomy v2 candidate, e.g. comparing two simultaneous motions | Medium |
| EVR-F08 | Overlap | P3's objective (sign meaning, MEC-P3-001) and P4's objective ("acceleration sign from simple graphs") both test acceleration sign. A v–t slope-sign item would provide evidence for both | Curriculum research node table | Assign speeding/slowing meaning to P3 and graph reading to P4. Tag mixed items with both nodes and never count them twice | Low |
| EVR-F09 | Ambiguous objective | T2 bundles two distinctions: zero resultant vs no forces, and zero resultant vs zero velocity. "Inertia" is in the node name, but no objective defines it. "Newton's first law" is not an official outcome title; the closest outcomes are ch.4 o.1 and o.3 | S2 viewer p.32 | Either split T2 into T2a (inventory vs sum, MEC-T2-002) and T2b (resultant vs velocity change, MEC-T2-001), or state the two sub-objectives explicitly. Define or drop "inertia" | Medium |
| EVR-F10 | Ambiguous objective | T1's "identify forces" combined with horizontal-only items may present incomplete free-body diagrams that omit weight and normal force. "Relevant" is undefined | Taxonomy scope. No FBD outcome in S2 | State "horizontal-component inventory; vertical forces exist and balance" in every item. Teacher to compare with textbook diagram practice | Medium |
| EVR-F11 | Missing edge | MEC-T4-001 refers to unequal accelerations, so it depends on T3, but there is no T3 → T4 edge | Taxonomy MEC-T4-001 | Add T3 → T4, or ban acceleration claims in T4 items | Medium |
| EVR-F12 | Over-broad edge | T2 → T4 applies only to the pair-vs-balance distinction | Section 4.1 | Narrow the edge, or split T4 into pair identification (T1 only) and pair vs balance (T1, T2) | Low |
| EVR-F13 | Anchor | T4 cites ch.4 o.9, which concerns the third law **and momentum conservation** | S2 viewer p.32 | Anchor T4 primarily to o.3–4. Mark o.9 as "related; momentum part excluded" | Low |
| EVR-F14 | Curriculum context gap | The official application contexts for Newton's laws (horse-drawn cart, boat towing, gun firing, space mission) mostly fall outside the slice's idealizations: friction is excluded and momentum or rocket motion is excluded. The horse-and-cart context bears directly on MEC-T4-002 | S2 viewer p.32 (content column) | Teacher to decide whether an idealized horse-and-cart transfer item, with the ground forces given, is acceptable. Otherwise record that the slice avoids the curriculum's own canonical contexts | Medium |
| EVR-F15 | Unverified dependency | Friction is not named in ch.4 outcomes or content. MEC-T2-001's proposed origin relies on everyday resistive forces | S2 viewer p.32 | Check where approved textbooks teach friction (EVR-UV09) before writing resistance-based contrasts | Low |
| EVR-F16 | Edge type | P4 → T2 is a representational dependency | Section 4.1 | Annotate as format-conditional | Low |
| EVR-F17 | Documentation | The edge list is a transitive reduction of the node-table prerequisites, but this is not stated | Curriculum research node table | State it explicitly, or list the direct edges | Low |
| EVR-F18 | Scope | P2 (1-D signed sums) covers a narrow part of ch.2. Documented vector difficulties concern 2-D graphical addition | S2 viewer p.31. R9 (transferred) | Keep 1-D for the slice, labelled as partial. Record EVR-C06 as a later candidate | Low |
| EVR-F19 | Confirmation | Calculus is present in ch.2 o.8–10, ch.3 o.2 and ch.4 o.2, as the repository states | S2 viewer pp.31–32 | No change. The "partial coverage" labelling stays mandatory | — |
| EVR-F20 | Missing concept | Mass as inertia and mass vs weight (EVR-C03) are not covered | S2 viewer p.32 | Item-level check or T2 sub-objective | Low |
| EVR-F21 | Overlap (official) | The laws of falling bodies appear in ch.3 o.5 and again in ch.6 o.1–2 (Galileo) | S2 viewer pp.31, 34 | Informational. Scope labels should say which chapter an item draws on | Low |
| EVR-F22 | Source/version | S7 shows that XI–XII textbooks, Physics included, are submitted by authors and publishers for NCTB approval in three-year cycles from 2026–27, in Bangla and English versions, under a "revised curriculum 2012". The approved book for a pilot cohort may therefore change by session, and whether S2 is that revised version is unknown | S7 | Before item authoring, pin the approved book, edition, language version and approval period for the cohort (EVR-UV02, UV03) | High |
| EVR-F23 | Taxonomy overlap | MEC-T1-002, MEC-T2-001 and MEC-T3-001 all express a force-implies-motion or force-sets-velocity pattern that R3 describes as one stable alternative view | R2, R3 (transferred). The taxonomy review protocol already keeps them competing | Treat them as one cluster in evaluation counts so the same response is not credited three times. Keep the separate IDs | Medium |
| EVR-F24 | Taxonomy overlap | MEC-T2-002 (inventory vs sum) and MEC-T4-002 (recipient bookkeeping) share the item feature "equal and opposite forces" | Taxonomy. The blueprint already flags it | No new action. Confirms the existing distinction requirement | — |

## 6. Common student misconceptions by major topic

Each row lists the existing taxonomy ID, what verified research says, and the evidence status. **No row has Bangladesh-specific evidence.** International sources show that a difficulty has been reported elsewhere. They do not establish prevalence, wording effects or the effect of Bangla-medium instruction here. R12 suggests that force and contact-force items in particular may behave differently across populations.

| Topic / node | Taxonomy ID | Verified research support | Label |
| --- | --- | --- | --- |
| Units (P1) | MEC-P1-001 | None located in this session | Proposed interpretation only |
| Vectors (P2) | MEC-P2-001 | R9: vector addition, magnitude and direction difficulties, mainly in 2-D graphical problems. 1-D sign-ignoring is not specifically shown in the abstract | Secondary-source supported (transferred; related, not specific) |
| Velocity (P3) | *(none; EVR-F07)* | R7: a position criterion used to compare velocities | Secondary-source supported (transferred). Candidate only |
| Acceleration (P3) | MEC-P3-001 | R8: several difficulties with acceleration as Δv/Δt. "Negative means slowing" is not named in the abstract | Secondary-source supported (transferred; related, not specific) |
| Motion graphs (P4) | MEC-P4-001 | R5: slope/height confusion (**direct**). R4: difficulty connecting graphs to concepts and to the real world | Secondary-source supported (transferred) |
| Motion graphs (P4) | *(none; EVR-C04/C05)* | R5: graph-as-picture, slopes of lines not through the origin, area under the curve | Secondary-source supported (transferred). Candidates only |
| Interactions (T1) | MEC-T1-001 | No specific verified source | Proposed interpretation only |
| Interactions (T1) | MEC-T1-002 | R2 and R3 cover common-sense motion-and-cause beliefs in general. A motion arrow drawn as a force is not specifically shown | Related only |
| Resultant/inertia (T2) | MEC-T2-001 | R3: a stable alternative force–acceleration view that hinders the first and second laws. R2 | Secondary-source supported (transferred; related family) |
| Resultant/inertia (T2) | MEC-T2-002 | No specific verified source | Proposed interpretation only |
| Force–acceleration (T3) | MEC-T3-001 | R3 (related family) | Related only |
| Force–acceleration (T3) | MEC-T3-002 | No specific verified source | Proposed interpretation only |
| Interaction pairs (T4) | MEC-T4-001 | R10: force viewed as a property of objects, with a call for emphasis on the relational third law | Secondary-source supported (transferred) |
| Interaction pairs (T4) | MEC-T4-002 | R10 (general third law only) | Related only |
| Ch.5–6 (outside the slice) | none | The repository's error opportunities (e.g. constant speed taken to mean zero work; field vs potential) have **no verified research source** in this register | Proposed interpretation only |

Research-informed candidates for a future taxonomy v2, listed here only: position criterion for velocity (R7), graph-as-picture and x–t slope (R5), area under v–t (R5), and 2-D vector addition (R9).

## 7. Assessment opportunities by concept

All rows are **Proposed interpretation · Teacher review required**. Formats follow the [item specification](ASSESSMENT_ITEM_SPECIFICATION_V1.md), for example `mcq_plus_constructed_reason`.

- "MCQ" means a selected response whose distractors are tied to a stated hypothesis. A lone MCQ never supports a diagnosis.
- "Numerical" means a calculation in which arithmetic or units are checked separately from the physics.
- "Conceptual" means prediction plus explanation.
- "Transfer" means a new context or representation with no repair cues.

| Concept | MCQ | Numerical | Conceptual | Transfer | Diagnostic-suitability caution |
| --- | --- | --- | --- | --- | --- |
| P1 | Choose which equivalent-unit statements describe the same quantity | Express a force in base units (kg·m·s⁻²) to match the actual ch.1 o.6 (EVR-F01) | Explain why relabelling does not change the length | Duration labels in place of length | Conversion-factor gaps imitate MEC-P1-001 |
| P2 | Resultant of collinear arrows with an explicit axis | Signed sums with an axis reversal | State the physical direction of the result | Displacement instead of force | Check signed arithmetic separately |
| P3 | Speeding up or slowing down for sign combinations | Δv over intervals from a velocity table | Explain using relative directions | Position-sequence narrative. Add a position-criterion probe (EVR-F07) | Vocabulary (speed/velocity; Bangla term pairs) |
| P4 | Which v–t trace has the greater acceleration (parallel vs crossing traces) | Gradient of straight segments, including lines not through the origin | Height vs slope explanation. x–t vs v–t contrast | Match a table to a graph. Avoid reusing the first picture | Graph-as-picture reading (R5) |
| T1 | Pick the complete horizontal inventory | — (no calculation needed) | Name the source and recipient of each force | Object between two stationary supports | Horizontal-only wording (EVR-F10) |
| T2 | Resultant for rest, constant velocity and accelerating states | Resultant of given forces (signed) | Inventory and sum asked separately | New constant-velocity context | Split sub-objectives (EVR-F09) |
| T3 | Acceleration ranking for m vs 2m at a fixed resultant | a = F/m ratios. Δv = aΔt only if EVR-C02 is accepted | Distinguish the initial state from the change | v–t traces with different intercepts | Reciprocal-ratio skill check |
| T4 | Compare paired-force magnitudes for unequal masses | — (magnitudes only. Acceleration only if T3 → T4 is accepted) | Separate per-body inventories | Person pushing a wall. A horse-and-cart item only if EVR-F14 is approved | Simultaneity wording |
| EVR-C01 | Same motion described from two frames | Relative velocity in 1-D | Why "at rest" depends on the frame | — | Only if the node is accepted |

**Reference instruments.** R1/R13 (FCI), R6 (FMCE) and the test included in R5 are published research instruments. They can inform item *design*. Their items must not be copied into product or evaluation content: content-use rights are unverified (EVR-UV17), and published items risk prior exposure or leakage. Any use of a published instrument for baseline measurement would need its own permission and review.

## 8. Decisions and assumptions in this register

1. **Rendered reading.** S2, S3, S4 and S7 were read from rendered images, because legacy-font extraction is unreliable. Structure, numbering and topic presence are labelled Officially verified. English glosses are paraphrases requiring teacher confirmation.
2. **Transferred research.** It is labelled "Secondary-source supported (transferred; non-Bangladesh)" so that the existing label set is kept rather than a new label invented.
3. **Citation rule.** Only works whose details were confirmed through Crossref, publisher or arXiv pages are cited. Claims go no further than the abstracts. Works recalled but not checked are listed as leads in section 2.3 without bibliographic details.
4. **Edge reading.** The repository's edge list was read as a transitive reduction of the node-table prerequisites. Under that reading, apparently missing edges such as P3 → T3 were not counted as errors (EVR-F17).
5. **No edits elsewhere.** Findings are recommendations. Candidate concepts were not added to any map, and no taxonomy ID was created or changed.
6. **Single cohort.** For applicability notes, "regular 2026 candidate, full syllabus" is used as the only verified cohort definition (S3, S4). Later cohorts remain unresolved.
7. **Source of the decisive fact.** The textbook-approval reading of S7 (EVR-F22) comes from the notice text alone. No approved book was located.

## 9. Unverified areas requiring teacher review

All items are **Unresolved · Teacher review required** unless the item states another owner.

| ID | Area | Next verification step |
| --- | --- | --- |
| EVR-UV01 | Pilot board, exam year and candidate status (regular vs irregular/improvement). Applicability to 2027/2028 cohorts | Read the chosen board's current notices for that cohort |
| EVR-UV02 | The approved Physics 1st-paper textbook(s), author, publisher, edition, approval period, language version and content rights, given the S7 approval cycle | Obtain the NCTB approval list or a lawful copy, and check its approval evidence |
| EVR-UV03 | Whether S2 is the "পরিমার্জিত শিক্ষাক্রম ২০১২" (revised curriculum 2012) cited in S7, or whether a newer revised document exists. The exact S7 issue date (partly handwritten) | Ask NCTB or the teacher. Compare documents |
| EVR-UV04 | Current exam format, question types and marks for the cohort. The 2012 allocation table is not current guidance | Read current board instructions |
| EVR-UV05 | The 2025 rearranged-syllabus exclusions within ch.1–4, which apply to irregular/improvement candidates under S3 | Obtain the rearranged syllabus |
| EVR-UV06 | S6 content. It served a bot-verification page on 4 Dec 2026 | A human should re-open it in a browser |
| EVR-UV07 | The English glosses of ch.1–6 outcomes in section 3. Bangla/English terminology, e.g. জড় কাঠামো rendered as "inertial frame", লম্বাংশ, action–reaction vs "interaction pair", and "deceleration/retardation" | Bilingual Physics teacher checks against the rendered PDF and textbook |
| EVR-UV08 | Edge dispositions and node splits proposed in sections 4–5 (EVR-F01–F18, C01–C07) | Teacher records Accept, Refine, Split, Narrow or Reject/Defer with reasons |
| EVR-UV09 | Textbook treatment of friction, mass vs weight, the constant-acceleration equations, area under v–t, free-body diagrams and the horse-and-cart context | Check the approved textbook |
| EVR-UV10 | Which P1–P4 content is already taught at SSC (classes 9–10), which would affect whether the P-nodes are revision checks. The SSC curriculum was not consulted | Check the SSC Physics curriculum and textbook |
| EVR-UV11 | **Any Bangladesh-specific evidence of prevalence for any misconception.** None was found. The search was limited | Run a fuller literature search covering Bangladesh journals and Bangla-language sources; later, consented and reviewed data collection |
| EVR-UV12 | How well international findings transfer to Bangla-medium and English-version HSC learners and their exam culture. R12 (a preprint) shows that cross-population item differences can be large | Teacher review of wording. Later, a local pilot analysis |
| EVR-UV13 | Methods, samples and limitations of R2–R10 beyond their abstracts | Read the full texts before relying on them for anything other than "difficulty reported elsewhere" |
| EVR-UV14 | The leads in section 2.3: the AIUB DSpace item, the *Bangladesh Journal of Physics* survey, and the Moroccan and Indonesian studies | Open and verify, or discard |
| EVR-UV15 | Scientific accuracy of every gloss, finding and assessment idea in this register | Qualified Physics teacher |
| EVR-UV16 | Outcome pages for ch.7–10 were not re-read in this session | Re-check if those chapters enter scope |
| EVR-UV17 | Content-use rights and access conditions for R1, R5 and R6 instruments | Check with the instrument publishers or maintainers before any use |

## 10. Validation record

- **4 Dec 2026, sources:** direct HTTP checks returned 200 for all seven S1–S7 URLs. S6 returned a bot-challenge page rather than content. PDFs were rendered and read as described in section 1. Crossref returned matching metadata for all eleven DOIs cited (R1–R11; R12 and R13 have no DOI). One DOI tried during the search resolved to an unrelated record and was discarded. Nothing from it is cited.
- **Repository:** this register is the only new file. The existing research documents, taxonomy, item specification, blueprint, benchmark and application code were read but not changed. No application tests were run, because no behaviour changed.
- **Not established:** curriculum applicability for any pilot, teacher approval, learner prevalence, diagnostic validity, or any learning effect.
