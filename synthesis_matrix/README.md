# Synthesis Matrix - Comprehensive Guide & Toolkit

This folder contains a complete synthesis matrix system for literature review. It was created because no papers were found attached in the workspace — this toolkit allows you to drop your PDFs in and instantly generate a matrix.

## What is a Synthesis Matrix?

A synthesis matrix is a table that organizes literature by sources and by themes/concepts to:
- Identify patterns, gaps, and contradictions across studies
- Compare methodologies, findings, and frameworks
- Synthesize literature for introduction/discussion sections
- Build arguments and research justification

## Files in this Package

| File | Purpose |
|------|---------|
| `Synthesis_Matrix_Template.csv` | Excel/Sheets ready - main source-based matrix |
| `Synthesis_Matrix_Template.md` | Markdown version - easy to read in GitHub/Docs |
| `Synthesis_Matrix_Thematic.md` | Theme-based matrix - pivots by concept |
| `Synthesis_Matrix_Filled_Example.md` | Example with 3 dummy papers to show how to fill |
| `generate_matrix.py` | Python script to auto-extract from PDFs in `/papers` folder |
| `papers/` | Drop your PDFs here |
| `README.md` | This guide |

## How to Use (Manual Method)

### 1. Source-Based Matrix (Start Here)
Use `Synthesis_Matrix_Template.csv` - One row per paper.

**Columns Explained:**

1.  **ID**: P01, P02...
2.  **Full Citation (APA)**: Complete reference
3.  **Year**: Publication year
4.  **Title**: Paper title
5.  **Research Aims / RQ / Hypothesis**: What did they ask?
6.  **Theoretical / Conceptual Framework**: What theory lens?
7.  **Methodology**: Qualitative/Quantitative/Mixed + Design (e.g., RCT, case study, survey, interviews, grounded theory)
8.  **Data Collection**: Instruments, interviews, datasets
9.  **Sample / Context / Population**: Who, where, N=
10. **Key Variables / Constructs**: IV, DV, themes studied
11. **Main Findings / Results**: Answer in authors' own terms + your words
12. **Conclusions / Implications**: So what?
13. **Limitations / Gaps Stated**: Authors' stated limitations
14. **Your Critical Appraisal / Gaps Identified**: YOUR critique - what's missing?
15. **Relevance to Your Research**: How does it inform your work? (High/Med/Low)
16. **Common Themes / Codes**: Keywords e.g., "self-evolution", "prompt optimization", "memory"
17. **Important Quotes / Pages**: Page numbers for direct quotes
18. **Notes**: Extra

### 2. Thematic Matrix (Second Step)
After completing source-based, use `Synthesis_Matrix_Thematic.md` to reorganize by THEME.

Rows = Papers, Columns = Themes you discovered. This reveals which papers discuss which themes.

### 3. Synthesis Steps

1.  **Read & Extract**: Fill one row per paper from abstract, methods, findings, conclusion
2.  **Code Themes**: As you read, add recurring concepts to "Common Themes" column
3.  **Cluster**: Group similar themes
4.  **Compare**: Look across rows - Where do authors agree/disagree? Which methods dominate?
5.  **Identify Gaps**: Where is evidence weak, contradictory, or absent?
6.  **Write Synthesis**: Use matrix to write: "While X et al. (2023) found..., Y (2024) contradicts this using [method]... This suggests gap in..."

## Automated Method

If you have PDFs:

```bash
mkdir -p synthesis_matrix/papers
# copy your PDFs into papers/
pip install PyPDF2 pandas openpyxl
python synthesis_matrix/generate_matrix.py
```

This will attempt to extract title, authors, abstract, methodology and populate a draft CSV. You must verify manually.

## Quality Checklist for Each Entry

- [ ] Is the citation complete?
- [ ] Did you capture BOTH what they DID and what they FOUND?
- [ ] Did you note methodology limitations?
- [ ] Did you differentiate author claims vs your interpretation?
- [ ] Did you note relevance to YOUR research question?

## Tips for Excellent Synthesis

1. **Don't just summarize** - actively compare: "Unlike P01's quantitative approach (N=500), P02 used qualitative interviews (N=12), leading to deeper but less generalizable insights on X."
2. **Use for argumentation**: Matrix should help you argue: "3 of 5 studies support A, but all were in context B, leaving gap in context C - which my study addresses."
3. **Color-code**: In Excel, use conditional formatting for Relevance (Green=High), or Methodology types
4. **Keep it living**: Update as you read more

## Next Steps for You

1. Upload/attach your papers to this chat or drop them into `synthesis_matrix/papers/`
2. Tell me your research question/topic -> I can auto-fill the matrix for you
3. Open `Synthesis_Matrix_Template.csv` in Excel/Google Sheets to start

---
**Need me to populate it?** Just upload papers and provide your research focus, and I will fill the entire matrix.
