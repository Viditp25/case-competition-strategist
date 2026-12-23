# Input hash commands

From the project root, run:

```bash
find SKILL.md references benchmark/cases benchmark/common_rubric.md benchmark/case_overlays.md -type f -print0 | sort -z | xargs -0 sha256sum > benchmark/replication_kit/admin/input_hashes.txt
```

Do not alter frozen inputs once runs begin. Create a new version/hash manifest when anything changes.
