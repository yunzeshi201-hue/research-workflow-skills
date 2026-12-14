# Research direction and publication opportunities

Use for a brief by research site or direction, open-problem review, publication opportunity comparison, or weekly research update. Use the user's requested brevity and start with the verified scope of their sites or saved projects. Treat site notes, user-reported lab status, primary results and proposed experiments as distinct evidence.

## Run a literature-to-direction round

Use this route when the user delegates search and screening and wants to judge the next research direction. It can also provide standalone citation tracing without a direction brief.

1. **Set the starting point.** Use a question, observation, figure, DOI, PDF, or authorized chat or project notes. Record the precise system, observable, known controls, and resource limits. Use the PDF bibliography where available. Verify seed identity against the paper or authoritative metadata. For a topic, search for a small group of relevant primary seeds with different roles or viewpoints.
2. **Trace one hop and search independently.** For each seed find works it cites (backward) and works that cite it (forward). Use the paper and a citation index; supplement sparse or unavailable index results with another index, publisher references, or exact-title and DOI searches. Run keyword queries for the exact system and observable, the strongest rival explanations, negative or null results, and adjacent systems. Deduplicate by DOI or stable record and reconcile preprint and final versions after comparing identity. Record why another hop would affect the decision before expanding.
3. **Check the evidence and the gap.** For decisive material inspect the primary figure, methods or other exact location. Record what was directly observed, the authors' interpretation, experimental conditions, and access level. An indexed citation is a candidate edge until the citing paper or its reference list verifies it. Record why it cites the source when the context is visible. For each proposed contribution, search its specific claim in the closest systems and compare material, observable, intervention and criterion. Report what the recorded search covered and any unresolved overlap.
4. **Present the decision.** Give two or three candidates when evidence supports them. For each, state the research question, nearest precedent and difference, strongest contrary evidence or rival, and the cheapest feasible comparison using existing data or samples first. Specify the observable, controls, what results favor each explanation, and what would leave them unresolved. Explain the provisional ordering by novelty, feasibility, and ability to distinguish the alternatives. If evidence supports fewer candidates, give those and the evidence needed to reopen the others.

Do routine lookup, verification, and screening without interim approvals. End the round when the evidence distinguishes the choices or when the bounded search leaves a decision-relevant gap. Ask the researcher which direction to advance, what specific evidence to seek, or what to park. Record their answer against the cited evidence and resume the relevant branch on a follow-up. An agent ranking does not advance a scientific branch. Proposing an experiment does not authorize running it.

### Record the search and handoff

Keep a compact search log with cutoff date, sources, actual queries, seed IDs, and important inclusion or exclusion reasons. For material citation edges record `citing_id`, `cited_id`, discovery source, verified location, citation purpose if visible, and verification status. Use [evidence-records.md](evidence-records.md) for the claim-level evidence. Keep the log with the requested local deliverables or summarize it in chat for a short round. Carry the same records, branch decision, and unresolved evidence into a follow-up.

### Query the citation index

The optional [OpenAlex helper](../scripts/chase_citations.py) collects bounded one-hop candidate edges from one or more verified DOIs or OpenAlex work IDs. It needs Python 3.10+ and network access. Run it from the skill directory and redirect the UTF-8 JSON to the task's search log if a file is useful.

```text
python scripts/chase_citations.py --limit 60 10.7717/peerj.4375
```

The helper records endpoint URLs and per-seed counts and errors. Forward results are newest first. If available, `OPENALEX_API_KEY` is read from the environment. This mode uses one bounded page in each direction. A cap, unindexed work, or failed request is a search gap. Inspect errors and use browser or literature tools and original references where available. The helper's output is discovery metadata. It supplies no validation of the citation context or scientific claim. [OpenAlex citation queries](https://help.openalex.org/how-to/api-recipes/#following-citations)

## Establish the state of the field

- Start from the site's cited evidence and latest accessible instructions or notes. Select primary anchors and follow their references and newer citing papers when available. Search the exact material, mechanism and measurement, then synonyms, competing explanations and adjacent systems with the same claimed contribution. Include contradictory or null results if they constrain the claim.
- For shortlisted topics compare up to three closest papers on material, observable, causal intervention or method, application conditions, and quantitative comparator. Verify journal status and DOI or stable identifier. Record the figure, table or method section if inspected, and state when only an abstract was accessible. Consolidate preprint and published versions, and check whether the gap is open in the exact system, solved in a neighboring system, already covered, or unclear within the recorded search. An empty search cannot establish originality.
- State the open problem as a question with observable consequences. Record one result that would weaken the preferred hypothesis and the cheapest measurement that gives competing explanations different predictions. Use existing samples or datasets first if they support the comparison.

## Compare momentum and article opportunity

| Question | Evidence |
| --- | --- |
| Is the subtopic gaining attention? | Compare adjacent equal periods, e.g. the last 12 complete months and the preceding 12. Use the same date field, database, fixed query, inclusion rule and broad-field denominator. Report dates, numerator/denominator, deduplicated record counts and independent groups when verifiable. Inspect primary milestones and track journal articles and preprints separately. Label small or incomplete samples as insufficient for a trend. Clearly qualify a milestone-based impression. |
| What could become a strong paper? | Write a one-sentence claim and specify who needs the result, the nearest prior and exact added contribution. Compare a mechanism route with an application or measurement route when both are meaningful. Require a discriminating control for mechanism, or a meaningful performance/measurement metric against a serious baseline under comparable conditions for an application. Reusable data and transfer to other systems strengthen the case when demonstrated. |
| What can we do next? | State available resources, key dependencies, expected result under each explanation, failure criterion and the most informative step feasible in two to four weeks. Prefer a small test with a clear decision. Journals may illustrate scope and evidence expectations. Never predict acceptance from venue prestige, attention alone, or simulated reviews. |

Prioritize candidates as advance, verify first, or watch. A new benchmark, competing explanation, or close prior should change a priority only if it changes the evidence, experimental feasibility, or claim. If demand is high but feasibility is weak, state both.

## Deliver and update

For the initial brief, provide one short entry per confirmed direction: demonstrated advance, open problem, best article angle, nearest verified evidence and next test. Lead with the most feasible near-term paper and the higher-upside dependency if they differ. In updates, compare with the last verified brief or baseline date. Search recent changes, then revisit the strongest opportunities and state why a priority changed. Keep venues and preprint status explicit, and say when there was no material development. Record the cutoff, sources and rationale so the next run can revisit them. Report any site or source access limitation as it arises.

### Method sources

- [ResearchStudio IdeaSpark and Scoop-Check](https://github.com/microsoft/ResearchStudio/blob/main/ResearchStudio-Idea/README.md) for turning a bottleneck into a comparable claim, and checking prior work by claim dimension. Its example corpus is machine learning.
- [AI Scientist novelty query loop](https://github.com/SakanaAI/AI-Scientist/blob/main/ai_scientist/generate_ideas.py) for using prior hits to refine queries. Interpret claims against inspected evidence.
- [bibliometrix thematic evolution](https://github.com/massimoaria/bibliometrix/blob/master/R/thematicEvolution.R) and [OpenAlex grouping](https://github.com/ourresearch/openalex-help/blob/main/content/api/grouping.md) for repeatable corpus comparisons. Field-specific coverage and date conventions still need checking.
