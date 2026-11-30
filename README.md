# Assignment 2 — Case 4: Build-A-LLM

Practical evidence package published at https://github.com/bartalkleinolsen/Case4_Deliverables. All seven sections contain evidence or explicitly documented limitations. The original requirements.html is the source of truth. Exact supplied prompts are preserved in instructor_prompts.json.

| Section | Evidence and status |
| --- | --- |
| 1 | Original 10 FineWeb documents (row indexes 0–9), extracted text, assistant-inspected topic map; see LEARNING.md |
| 2 | UTF-8 bits/bytes for the first sentence; 4,731 o200k_base tokens; round trips verified |
| 3 | Actual student Windows CPU training and sampling results; see VERIFIED_RESULTS.json |
| 4 | 16 real runs via the API of the exact prescribed SLM Testing app; prompts, settings and CPU statuses saved |
| 5 | Three original English OpenAssistant questions and directly linked answers; source message IDs preserved |
| 6 | Real model responses are separate from independently executed code answers; see COMPARISON.md |
| 7 | Actual student local model run, model-selection screenshot and response screenshot; unrelated response preserved |

## Reproduce

Use Python 3.12 on Windows. From this folder in PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe prepare_data.py
```

The archived JSON is reused to preserve the exact source snapshot. Python automated the extraction and representations. CyberChef and Tiktokenizer were not manually operated; bytes/token encoding and round trips were checked programmatically. No student clicks in those tools are claimed. The source’s forum heading and timestamp are retained in the first sentence rather than silently removed.

Local training was already completed by the student. To perform another run, archive the existing results folder first; do not overwrite the original evidence.

```powershell
.\.venv\Scripts\python.exe 03_train_small_model/train.py
.\.venv\Scripts\python.exe 03_train_small_model/sample.py sky
.\.venv\Scripts\python.exe 03_train_small_model/sample.py corpus
```

Training updates run for approximately 60 seconds on CPU; generation adds wall time. Sky sampling legitimately failed on an unseen token; the corpus fallback generated 100 completions. Training loss is not validation accuracy.

Remote model exercises can be reproduced separately by installing requirements_remote.txt and running 04_base_and_assistant/run_online.py, then 06_hallucinations_thinking_tools/run_comparisons.py. These use the instructor’s app API, not a replacement implementation. They require an available shared remote service and will overwrite their response records, so archive original evidence first. The app API does not expose a sampling seed. Shared server identity is supported by requested model IDs, load confirmations and returned execution status, not direct remote-weight inspection.

For the independent arithmetic check, run 06_hallucinations_thinking_tools/verify_calculations.py. It uses Decimal arithmetic and a separate integer-unit cross-check. Those answers are not model outputs.

## Submission and participation

Keep .venv, caches, __pycache__ and downloaded third-party model weights out of GitHub. The tiny model checkpoint is required exercise evidence and is included. Public GitHub repository: https://github.com/bartalkleinolsen/Case4_Deliverables. All seven sections contain evidence or explicitly documented limitations. Use the public repository link above for submission. The master Word document has not been changed.

Code and preparation were AI-assisted. The student supplied evidence of the actual local training/sampling run and local LM Studio model response. Remote comparisons were assistant-operated. No video viewing, manual tool use, independent code authorship or personal conceptual review is invented. Each section has a short LEARNING.md for explanation and business relevance. Anthropic and IBM resources in requirements.html remain exam preparation; no extra submission is required for them.

## Remaining limitations

Section 2 representations were generated and checked using code; the CyberChef and Tiktokenizer GUIs were not operated. Section 6 deliberately preserves the tiny assistant’s failed article responses and two thinking-model outputs truncated at the generation budget. Section 7 records an unrelated answer to the pelican prompt rather than claiming a successful joke. The exercise runs are documented; model failure is not silently converted into success. No video viewing or completed exam preparation is claimed.
