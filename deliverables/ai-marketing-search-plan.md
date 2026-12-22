# AI marketing answers: implementation and editorial plan

Prepared December 20, 2026.

The site should help B2B founders and marketing operators answer practical questions about using AI. The strongest editorial focus is workflow quality, proof, human ownership, and decisions tied to qualified opportunities. Search demand and query volumes have not been measured.

## Implemented locally

The new `/ai-in-marketing/` guide answers eight questions. The homepage, Insights themes, and footer link to it. It connects readers to existing articles about strategy, credibility, agent controls, and search visibility.

Search templates now provide a connected Person, WebSite, WebPage, BlogPosting, and breadcrumb graph. Existing FAQ markup remains tied to the page's visible answers. Open Graph and Twitter descriptions use the same fallback as the search description. Articles display their author and an update date when applicable. The homepage title identifies Bill and his subject matter. A generated robots.txt points to the sitemap. The Insights sharing image no longer uses a placeholder service.

These are source changes. No commit, push, deployment, search-console submission, or ranking improvement is claimed.

## Drafts for Bill's review

| Question | Source | Distinct contribution |
| --- | --- | --- |
| Which workflow should we automate first? | `content/blog/choose-first-ai-marketing-workflow.md` | Compare candidates by inputs, reviewability, consequences, and usable capacity. |
| How should we review content before publication? | `content/blog/review-ai-marketing-content-before-publishing.md` | Check claim scope, source support, positioning, permissions, and final ownership. |
| How do we measure AI marketing ROI? | `content/blog/measure-ai-marketing-roi.md` | Separate capacity estimates, realized cash savings, and pipeline evidence. |

All three use `draft: true`. They render with `hugo --buildDrafts` and remain absent from the normal build. They link to the guide. Add guide links to these posts when their publication is approved.

The voice was checked against the current PCP start page, writing guide, actual writing samples, canonical context, content POV, content process, book context, and current-state notes. Drafts use Bill's established position on proof, human judgment, and workflow-first marketing. They do not invent client experiences. Illustrative scenarios and calculation assumptions are labeled.

## Existing coverage to strengthen

Use the existing agent-controls article for questions about permissions and approval. Use “Just Enough Automation in Marketing” for the boundary between automation and customer relationships. Use the SEO/AEO/GEO article for search-discovery questions. Update these articles when specific evidence or examples warrant it, rather than producing parallel pages for every wording of a question.

Potential next articles need a distinct operating decision and Bill's firsthand context:

| Reader question | Context needed before drafting |
| --- | --- |
| How do I turn customer interviews into usable messaging with AI? | A permission-safe example of the judgment between themes and positioning. |
| What should an AI campaign reporting workflow actually report? | A sample decision, input data, and the follow-up action the report enabled. |
| When should an AI marketing workflow become a reusable skill? | A workflow Bill rebuilt, why the first version failed, and what changed. |

## Claim ledger

| Claim | Source and type | Verification | Reviewer and action |
| --- | --- | --- | --- |
| Established SEO practices apply to Google AI search; special AI schema is not required. | Google's opened AI optimization guide, primary: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | Pass. The guide supports both statements and says inclusion is not guaranteed. | Codex. Link retained in the guide. |
| Proof, human judgment, workflow ownership, and sales-qualified opportunities reflect Bill's established POV. | Current PCP content-pov, book-context, and assistant-writing-guide, internal. | Pass for editorial alignment. These are recommendations, not measured client outcomes. | Codex. Bill reviews the final judgment and voice. |
| Three-hour workflow reduced to one hour, valued at $75/hour, ten runs, $300 added costs. | Constructed example, illustrative. | Arithmetic passes: $150 per run, $1,500 capacity, $1,200 after assumed incremental costs. No realized return claimed. | Codex. Keep the illustrative label and the capacity/cash distinction. |
| Draft claims drift from a faster reporting task to a quantified cost reduction. | Constructed example, illustrative. | Explicitly labeled as an example, not a customer result. | Codex. No external attribution or performance claim. |
| Titles, descriptions, canonical links, schema JSON, guide links, and draft exclusion render correctly. | Local production-version build and `scripts/check-search-output.py`, direct output. | Pass on 345 sitemap pages. Draft previews also render. | Codex. Re-run after changes. JSON validation is not a Google rich-result eligibility test. |

No search volume, ranking, citation-rate, customer ROI, or traffic increase is asserted.

## Validation and publishing

Build with the deployment's Hugo version, currently 0.120.2:

```sh
hugo --destination /tmp/carney-search-build --minify
python3 scripts/check-search-output.py /tmp/carney-search-build
hugo --buildDrafts --destination /tmp/carney-search-preview --minify
```

The normal production build passed with Hugo 0.120.2. The locally installed Hugo 0.161.1 also builds, but emits existing deprecation and raw-HTML warnings. The deployed version did not emit those warnings. Upgrading Hugo requires a separate compatibility review.

Before publishing each draft, Bill should confirm the recommendation and voice. Use a real example only if its accuracy and publication permissions are established. Change `draft` to `false`, set the actual publication date, and link the post from the relevant section of the guide. Rebuild and check links.

After deployment, verify the live routes, sitemap, and crawler access. Review Search Console and Bing Webmaster Tools for indexing and actual queries. Use observed reader questions to choose later updates. Test a consistent set of AI-marketing questions periodically and record actual citations; do not confuse an occasional model mention with durable visibility.
