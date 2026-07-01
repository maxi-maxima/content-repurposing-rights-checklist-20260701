# content-repurposing-rights-checklist-20260701

A CSV checklist gate for creators reusing media assets in AI-generated videos and posts.

## Pain point
AI video and content automation make it easy to reuse assets without tracking rights, attribution, or commercial-use status. Small teams need a simple pre-publish gate.

## Why now
Trending AI media tools and automation workflows increase licensing mistakes. A local, dependency-free checklist is practical for creators and developer marketers.

## Install / run
Requires Python 3.10+ and no third-party packages.

```bash
python src/content_repurposing_rights_checklist_20260701.py --help
python src/content_repurposing_rights_checklist_20260701.py examples/assets.csv
python tests/self_check.py
```

## Example

Input is in `examples/`.

```bash
python src/content_repurposing_rights_checklist_20260701.py examples/assets.csv
```

Output:

```text
assets=1 issues=0
```

## Roadmap
- Generate attribution blocks
- Add Creative Commons URL validation
- Export Notion/Markdown inventory

## License
MIT
