# Research Synthesis: AI and Digital Health in India

**Course:** Prompt Engineering, AI & ML for Healthcare Managers | MBA Healthcare Management  
**Purpose:** Maintain a transparent evidence register for research claims about Indian healthcare and digital health.

## What the demo does
`demo.py` validates the structure and completeness of `source_register.csv`. It does **not** access Perplexity, search the web, verify whether a source supports a claim, or produce a literature review.

## Run
```bash
python demo.py
python -m unittest -v
```

## Evidence workflow
For each claim, record the exact source, publication date, source type, URL, access date, and verification status. Open the source and record the specific passage or page supporting the claim. Prefer official datasets, government publications, peer-reviewed research and primary documentation. Keep conflicting findings visible.

## Limitations
A structurally valid CSV is not proof of evidence quality. Claims remain unverified until a reviewer checks the underlying sources and records the evidence. Do not describe this tool as a Perplexity integration or systematic review.
