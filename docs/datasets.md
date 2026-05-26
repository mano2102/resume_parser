# Dataset Guidelines

This document describes the dataset layout and recommended dataset practices for the HireSense AI platform.

## Dataset structure

Place raw and processed dataset files under the `datasets/` folder. Recommended file types:

- CSV for structured candidate and job metadata
- JSONL for document-level resume and job description data
- Parquet for analytics-ready feature tables

## Common dataset categories

- `candidates/` — resume text, extracted attributes, skill vectors
- `jobs/` — job descriptions, role requirements, hiring criteria
- `reference/` — skill taxonomy, synonym maps, title normalization rules

## Minimum dataset fields

For resume and candidate profile ingestion, include:

- `candidate_id`
- `resume_text`
- `skills`
- `experience_years`
- `education_levels`
- `locations`

For job description ingest, include:

- `job_id`
- `job_title`
- `job_description`
- `required_skills`
- `preferred_skills`

## Dataset versioning

- Track dataset revisions with source-control-friendly formats.
- Use separate files for training, validation, and evaluation splits.
- Keep data transformation recipes in notebooks or pipeline code rather than embedded in raw files.
