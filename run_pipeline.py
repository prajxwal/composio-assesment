"""
run_pipeline.py
Master execution pipeline for the Composio 100 App Research project.
Runs all 5 stages in sequence:
  1. Composio Catalog Sweep (Stage 1)
  2. Dataset Synthesis & Pydantic Validation (Stage 2)
  3. Deterministic Statistical Pattern Analysis (Stage 3)
  4. Two-Pass Verification Audit (Stage 4)
  5. Interactive Case Study HTML Generation (Stage 5)
"""

import sys
import os
import subprocess
from pathlib import Path

# Force UTF-8 on Windows console
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

def run_step(step_name: str, script_name: str):
    print("\n" + "=" * 75)
    print(f"[*] RUNNING: {step_name} ({script_name})")
    print("=" * 75)
    script_path = SRC_DIR / script_name
    result = subprocess.run([sys.executable, str(script_path)], cwd=str(BASE_DIR))
    if result.returncode != 0:
        print(f"[!] ERROR: {step_name} failed with exit code {result.returncode}")
        sys.exit(result.returncode)
    print(f"[+] COMPLETED: {step_name}")

def main():
    print("=" * 75)
    print("COMPOSIO AI PRODUCT OPS: 100 APP RESEARCH PIPELINE")
    print("=" * 75)
    
    # Run all stages
    run_step("Stage 1: Composio Catalog Sweep", "stage1_composio_sweep.py")
    run_step("Stage 2: Pydantic Validation & Dataset Builder", "build_research_dataset.py")
    run_step("Stage 3: Statistical Pattern Analysis", "pattern_analysis.py")
    run_step("Stage 4: Stratified Verification Audit", "verification_loop.py")
    run_step("Stage 5: Standalone HTML Dashboard Generator", "generate_html.py")
    
    print("\n" + "=" * 75)
    print("[+] FULL PIPELINE COMPLETED SUCCESSFULLY!")
    print(f"[-] Output Dashboard: {BASE_DIR / 'index.html'}")
    print(f"[-] Master Dataset  : {BASE_DIR / 'data' / 'research_data.json'}")
    print("=" * 75)

if __name__ == "__main__":
    main()
