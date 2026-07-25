"""
Synthesis Matrix Auto-Generator
Part of DeepResearchAgent toolkit

Place PDFs in synthesis_matrix/papers/ then run:
    python synthesis_matrix/generate_matrix.py

Dependencies:
    pip install PyPDF2 pandas

This script does NOT require LLM API keys - it does heuristic extraction.
For LLM-powered extraction, integrate with DeepResearchAgent's deep_analyzer tool.

Outputs:
    - synthesis_matrix_auto_filled.csv
    - synthesis_matrix_auto_filled.md
"""

import os
import re
import csv
from pathlib import Path

PAPERS_DIR = Path(__file__).parent / "papers"
OUTPUT_CSV = Path(__file__).parent / "Synthesis_Matrix_Auto_Filled.csv"
OUTPUT_MD = Path(__file__).parent / "Synthesis_Matrix_Auto_Filled.md"

try:
    from PyPDF2 import PdfReader
    HAS_PYPDF2 = True
except ImportError:
    HAS_PYPDF2 = False
    print("PyPDF2 not installed. Install via pip install PyPDF2 or will use filename heuristic only.")


def extract_text_from_pdf(pdf_path):
    if not HAS_PYPDF2:
        return ""
    try:
        reader = PdfReader(str(pdf_path))
        text = ""
        for page in reader.pages[:10]:  # first 10 pages enough for metadata
            try:
                text += page.extract_text() + "\n"
            except:
                continue
        return text
    except Exception as e:
        print(f"Failed to read {pdf_path}: {e}")
        return ""

def heuristic_parse(text, filename):
    """Very simple heuristic parsing - YOU SHOULD VERIFY MANUALLY"""
    data = {}
    
    # Year: look for 19xx or 20xx in text or filename
    year_match = re.search(r'(19|20)\d{2}', text[:2000] + filename)
    data['Year'] = year_match.group(0) if year_match else ""
    
    # Title: first big line or filename
    lines = [l.strip() for l in text.split('\n') if len(l.strip()) > 20]
    title_candidate = lines[0] if lines else filename.replace('.pdf','').replace('_',' ')
    if len(title_candidate) > 150:
        title_candidate = title_candidate[:150] + "..."
    data['Title'] = title_candidate
    
    # Authors: heuristic
    # Look for near top: lines with commas and capitalization
    data['Citation'] = f"{filename} - needs manual formatting"
    
    # Research Aims: look for abstract
    abstract_match = re.search(r'abstract[^\n]*\n(.{200,1200})', text, re.IGNORECASE | re.DOTALL)
    if abstract_match:
        data['Aims'] = abstract_match.group(1).strip()[:500].replace('\n',' ')
    else:
        data['Aims'] = text[:800][:500].replace('\n',' ') if text else "Missing - fill manually"
    
    # Methodology keywords
    methods_keywords = []
    for kw in ["qualitative", "quantitative", "mixed methods", "case study", "survey", "experiment", "interview", "ethnography", "grounded theory", "RCT", "longitudinal", "cross-sectional", "systematic review", "meta-analysis"]:
        if kw.lower() in text.lower():
            methods_keywords.append(kw)
    data['Methodology'] = ", ".join(methods_keywords) if methods_keywords else "Not detected"
    
    # Findings: look for results/conclusion sections
    results_match = re.search(r'(results?|findings?|conclusion)[^\n]*\n(.{200,1000})', text, re.IGNORECASE | re.DOTALL)
    data['Findings'] = results_match.group(2).strip()[:600].replace('\n',' ') if results_match else "Not detected - read paper"
    
    # Limitations
    limit_match = re.search(r'(limitation|future work)[^\n]*\n(.{100,800})', text, re.IGNORECASE | re.DOTALL)
    data['Limitations'] = limit_match.group(2).strip()[:400].replace('\n',' ') if limit_match else ""
    
    # Themes: simple keyword extraction
    common_themes = []
    theme_list = ["self-evolution", "memory", "tool", "agent", "prompt", "reasoning", "planning", "reflection", "trading", "evaluation", "benchmark"]
    for t in theme_list:
        if t in text.lower():
            common_themes.append(t)
    data['Themes'] = ", ".join(common_themes)
    
    return data

def generate():
    print(f"Looking for papers in {PAPERS_DIR}")
    PAPERS_DIR.mkdir(exist_ok=True)
    
    pdfs = list(PAPERS_DIR.glob("*.pdf"))
    if not pdfs:
        print("No PDFs found in synthesis_matrix/papers/. Creating empty template.")
        print("Place your PDFs there and re-run.")
        # Copy template
        template_csv = Path(__file__).parent / "Synthesis_Matrix_Template.csv"
        if template_csv.exists():
            import shutil
            shutil.copy(template_csv, OUTPUT_CSV)
            print(f"Copied template to {OUTPUT_CSV}")
        return
    
    print(f"Found {len(pdfs)} PDFs")
    
    rows = []
    for idx, pdf_path in enumerate(pdfs, start=1):
        print(f"Processing {pdf_path.name}...")
        text = extract_text_from_pdf(pdf_path)
        parsed = heuristic_parse(text, pdf_path.name)
        
        row = {
            'ID': f"P{idx:02d}",
            'Citation_APA7': parsed.get('Citation',''),
            'Year': parsed.get('Year',''),
            'Title': parsed.get('Title',''),
            'Research_Aims_RQ_Hypotheses': parsed.get('Aims',''),
            'Theoretical_Framework': "MANUAL",
            'Methodology_Design': parsed.get('Methodology',''),
            'Data_Collection_Analysis': "MANUAL",
            'Sample_Context_Population': "MANUAL",
            'Key_Constructs_Variables': "MANUAL",
            'Main_Findings_Results': parsed.get('Findings',''),
            'Conclusions_Implications': "MANUAL",
            'Limitations_Author_Stated': parsed.get('Limitations',''),
            'Critical_Appraisal_Gaps_You_Identify': "MANUAL - YOUR ANALYSIS",
            'Relevance_to_Your_Study': "MANUAL",
            'Common_Themes_Codes': parsed.get('Themes',''),
            'Key_Quotes_Page_Numbers': "MANUAL",
            'DOI_Link': "MANUAL",
            'Notes': f"Auto-extracted from {pdf_path.name}. VERIFY!"
        }
        rows.append(row)
    
    # Write CSV
    fieldnames = list(rows[0].keys())
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {OUTPUT_CSV}")
    
    # Write Markdown
    with open(OUTPUT_MD, 'w', encoding='utf-8') as f:
        f.write("# Auto-Generated Synthesis Matrix (DRAFT - VERIFY!)\n\n")
        f.write(f"Generated from {len(rows)} PDFs. This is heuristic extraction - MUST verify manually.\n\n")
        # header
        f.write("| " + " | ".join(fieldnames) + " |\n")
        f.write("| " + " | ".join(["---"]*len(fieldnames)) + " |\n")
        for r in rows:
            clean_row = [str(r[k]).replace('|','/').replace('\n',' ').replace('\r',' ')[:200] for k in fieldnames]
            f.write("| " + " | ".join(clean_row) + " |\n")
    print(f"Wrote {OUTPUT_MD}")

if __name__ == "__main__":
    generate()
