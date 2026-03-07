# Automated Grading of Handwritten CS Answer Scripts

### Project #21 | Mid-Semester Presentation

---

## 1. Problem Statement

CS answer scripts are uniquely challenging for automated processing:

- Answers **mix natural language, pseudocode, math notation, and diagrams**
- Manual grading is **slow** (~5-10 min/script) and **inconsistent** across graders
- Generic OCR **fails on mixed-content handwritten pages** — it can read text but cannot understand structure
- **No existing system** performs rubric-aligned grading on handwritten CS exams

### Our Goal

> **Input:** Scanned handwritten CS answer sheet  
> **Output:** Per-question structured extraction + rubric-aligned scores + justification

---

## 2. Paper Understanding

### 2.1 Donut — Document Understanding Transformer without OCR  
*ECCV 2022 | Kim et al.*

| Component | Detail |
|---|---|
| **Architecture** | Swin Transformer (encoder) → BART (decoder) |
| **Key Innovation** | OCR-free — learns to read text directly from pixels |
| **How it works** | Takes document image → generates structured JSON output |
| **Pretraining** | Self-supervised on synthetic documents (SynthDoG, 2M images) |
| **Strengths** | No external OCR dependency; unified architecture; competitive with OCR-based pipelines |
| **Limitations** | Pretrained on **printed/rendered text** — domain gap with handwriting; **no diagram understanding**; degrades on text-dense images |

### 2.2 Pix2Struct — Screenshot Parsing as Pretraining  
*ICML 2023 | Wei et al.*

| Component | Detail |
|---|---|
| **Architecture** | ViT (encoder) → T5-style (decoder) |
| **Key Innovation** | Pretrained on 80M web screenshots → HTML parse prediction |
| **Variable Resolution** | Preserves aspect ratio — critical for answer sheets of varying sizes |
| **Strengths** | **Spatial/layout sensitivity** — excels on diagrams, charts, tables; SOTA on AI2D, ChartQA |
| **Limitations** | Web screenshot pretraining → distribution shift to handwritten content; high-res inference is compute-heavy |

### 2.3 Key Limitation of Both Models

Neither model has seen handwritten CS exam content during pretraining. **Bridging this domain gap is the core research challenge.**

---

## 3. Our Architecture

```
┌─────────────────────────────────────────────────────┐
│              Scanned Answer Sheet Image              │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
        ┌──────────────────────────┐
        │     STAGE A: DONUT       │
        │   (Primary Extractor)    │
        │                          │
        │  Extracts:               │
        │  • Question ID           │
        │  • Text content          │
        │  • Code fragments        │
        │  • Answer type           │
        │  • Marks allocation      │
        └──────────┬───────────────┘
                   │
                   ▼
        ┌──────────────────────────┐
        │   STAGE B: ROUTER        │
        │   (Answer-Type Decision) │
        │                          │
        │  Is this a diagram,      │
        │  flowchart, or chart?    │
        └─────┬──────────┬────────┘
              │          │
         NO   │          │  YES
              ▼          ▼
    ┌──────────┐  ┌──────────────────┐
    │ Use Donut│  │ STAGE C:         │
    │ output   │  │ PIX2STRUCT       │
    │ as-is    │  │ (Diagram Parser) │
    │          │  │                  │
    │          │  │ Extracts:        │
    │          │  │ • Diagram type   │
    │          │  │ • Nodes/edges    │
    │          │  │ • Structure      │
    └─────┬────┘  └────────┬─────────┘
          │                │
          └───────┬────────┘
                  ▼
        ┌──────────────────────────┐
        │   STAGE D: LLM GRADER   │
        │                          │
        │  Input: Rubric +         │
        │         Structured JSON  │
        │  Output: Per-rubric      │
        │          scores +        │
        │          justification   │
        └──────────────────────────┘
```

### Key Design Choice

**Donut is the primary model** — handles ~80% of CS answers (text, code, definitions, algorithm steps).  
**Pix2Struct is conditional** — only invoked when the answer type involves diagrams, flowcharts, or charts.  
This avoids redundant compute and plays to each model's strength.

---

## 4. Novelty — Three Research Contributions

### Contribution 1: New Task Formulation
First rubric-aligned grading pipeline for handwritten CS answer scripts using OCR-free document understanding. Existing work focuses on typed/digital submissions or simple letter/digit recognition.

### Contribution 2: Conditional Routing Architecture
Donut-primary + Pix2Struct-on-demand pipeline. No existing work combines these two models with an answer-type router. This is a principled design — not all answers need visual parsing.

### Contribution 3: CS Answer Benchmark Dataset
A small annotated benchmark of CS handwritten answers with per-rubric labels **does not exist** in the literature. Even 100-200 annotated samples would be a genuine contribution.

---

## 5. Data Strategy — Three Scenarios

We have designed the project to **adapt to data availability**:

### Scenario A: Best Case
**Data:** Question papers + handwritten answer sheets (300+ images)

| Step | Action |
|---|---|
| Annotation | Label each answer with structured JSON ground truth |
| Training | Full fine-tuning of Donut on `donut-base` with CS answer schema |
| Diagram subset | Fine-tune Pix2Struct on diagram-type answers |
| Grading | LoRA fine-tune Qwen-8B or use Gemini API with rubric prompting |

### Scenario B: Medium Case
**Data:** Only question papers (large set) + few handwritten answer sheets

| Step | Action |
|---|---|
| Synthetic data | Adapt **SynthDoG** to generate CS-style synthetic answers (code, pseudocode, math) with handwriting fonts |
| Few-shot real | Augment synthetic data with the limited real samples |
| Training | Fine-tune Donut on synthetic + real mix |
| Grading | Gemini API with structured prompting |

### Scenario C: Minimal Case
**Data:** Few samples from library website (question papers only)

| Step | Action |
|---|---|
| Zero-shot | Use `donut-base` as a text reader (no fine-tuning) |
| Post-processing | Rule-based cleanup of Donut's raw output |
| Grading | Gemini API with rubric-conditioned prompting |
| Novelty focus | Shift contribution to **architecture design + routing evaluation + baseline comparisons** |

> **Key point:** Our pipeline degrades gracefully. Even in Scenario C, we have a working end-to-end system. The research contribution shifts from fine-tuning to architecture + evaluation.

---

## 6. Live Demo: Donut on a Real CS Question Paper

### What we did
Fed `image.png` (a real CS exam question paper) to the pre-trained Donut model (CORD receipt variant).

### What the model read (despite being trained on receipts, not CS papers)

| Content Type | Extracted Text |
|---|---|
| **Question text** | *"What is the pre-condition for the following code snippet?"* |
| **Code fragments** | `result = x;`, `else {`, `for (i = 0; i < n-1; i++)` |
| **Loop structures** | `for (j = 0; j <= i; ...)`, `for (k = 0; k < p; k++)` |
| **Matrix operations** | `[i][j] = C[i][j] + A[i][k] * B[k][j]` |
| **CS-domain terms** | *"state transition diagram"*, *"CTL"*, *"LTL property"* |
| **Marks annotation** | *"2M"* |

### What went wrong (expected)
- Output forced into receipt JSON schema (`nm`, `price`, `cnt`) — **wrong task prompt**
- Multilingual hallucination at the end — model ran out of meaningful tokens
- Some OCR errors on handwritten-style content (`く` for `<`, `1` for `i`)

### What this proves
> **The base model CAN read handwritten CS content.** The output format is wrong because we used the CORD task prompt. After fine-tuning with our custom schema (`<s_cs_answer>` → `{question_id, answer_type, content, code_spans}`), the structured output will match our needs.

---

## 7. Team Structure

| Member | Role | Responsibility |
|---|---|---|
| **Member 1 (Tanay)** | Pipeline Engineer | Donut/Pix2Struct inference, router logic, end-to-end pipeline integration, demo |
| **Member 2** | Dataset Engineer | Answer sheet collection, image preprocessing, synthetic data generation (SynthDoG-CS), `metadata.jsonl` creation |
| **Member 3** | Rubric & Grading Specialist | Rubric design per question type, ground-truth annotation (per-rubric labels), LLM grading prompt engineering, evaluation metrics |

All three members collaborate on: report writing, ablation design, viva preparation.

---

## 8. End-Semester Execution Plan

### Plan A: With Donut Fine-Tuning
*Requires: 150+ annotated answer sheets by Week 2, stable GPU access (Colab/Kaggle)*

| Week | Tanay (Pipeline) | Member 2 (Dataset) | Member 3 (Rubrics) |
|---|---|---|---|
| **1** (Mar 7–14) | Build baseline: Donut text reader → Gemini API grading. Get end-to-end demo working. | Collect answer sheets from library, seniors, past exams. Target 150+ images. Set up image preprocessing (crop, clean, normalize). | Define rubric schema per question type (definition, code, algorithm, diagram). Design JSON annotation format. |
| **2** (Mar 14–21) | Add Pix2Struct inference for diagram questions. Build answer-type router. | Annotate collected images into `metadata.jsonl` with ground-truth JSON parses. Generate synthetic samples with SynthDoG if real data is insufficient. | Annotate ground-truth rubric scores for each answer. Create rubric prompt templates for LLM grading. |
| **3** (Mar 21–28) | Fine-tune Donut on annotated dataset (Colab/Kaggle GPU). Register custom tokens, train with CS answer schema. | Continue annotation. Split data into train/val/test. Augment with synthetic data if needed. | Integrate rubric-conditioned grading into pipeline. Test Gemini API with structured Donut output vs raw text. |
| **4** (Mar 28–Apr 6) | Run ablations. Polish demo. Debug edge cases. | Finalize dataset documentation. Prepare dataset contribution section for report. | Compute evaluation metrics (MAE, rubric F1, Cohen's Kappa). Write evaluation section of report. |
| **Final days** | All: LaTeX report, demo prep, viva rehearsal | | |

### Plan B: Without Donut Fine-Tuning (Safety Net)
*If dataset is too small (<100 samples) or GPU access is unreliable*

| Week | Tanay (Pipeline) | Member 2 (Dataset) | Member 3 (Rubrics) |
|---|---|---|---|
| **1** (Mar 7–14) | Build baseline: Donut-base (text reader mode) → Gemini API for structured parsing + grading. Get end-to-end demo working. | Collect whatever answer sheets are available (even 20-30). Set up image preprocessing. | Define rubric schema. Design Gemini API prompt templates for rubric-aligned grading. |
| **2** (Mar 14–21) | Add Pix2Struct for diagram questions. Build simple router (keyword-based from question text). Integrate Gemini for structured parsing of Donut raw output. | Annotate available images with ground-truth scores. Explore synthetic data generation as bonus. | Annotate rubric scores. Test multiple LLM prompting strategies (zero-shot, few-shot, chain-of-thought). |
| **3** (Mar 21–28) | Run ablations: (1) Donut+Gemini vs OCR+Gemini vs Gemini vision-only, (2) with/without Pix2Struct routing, (3) raw text vs structured JSON input to grader. | Prepare evaluation dataset (even 20 samples with scores is enough for meaningful ablation tables). | Compute metrics. Analyze failure cases. Write evaluation section. |
| **4** (Mar 28–Apr 6) | Polish demo. Fix edge cases. | Dataset documentation. | All: LaTeX report, demo prep, viva rehearsal. |

### What Changes Between Plan A and Plan B

| Aspect | Plan A (Fine-Tuned) | Plan B (Zero-Shot) |
|---|---|---|
| Donut output | Custom CS JSON schema | Raw text (parsed by Gemini) |
| Novelty claim | Fine-tuned model + benchmark dataset | Architecture + routing + evaluation framework |
| Expected marks | 40-50/50 (with bonus) | 35-40/50 (solid, no bonus) |
| Risk | Higher — depends on data + GPU | Lower — everything works today |
| Ablation highlight | Zero-shot vs fine-tuned | Pipeline comparison across methods |

> **Strategy:** Start executing Plan B immediately (it works today). Switch to Plan A as soon as Member 2 delivers 150+ annotated samples and GPU access is confirmed. Plan B outputs are never wasted — they become the baseline for Plan A's ablation study.

---

## 9. Planned Ablation Studies

| Ablation | What it tests |
|---|---|
| **Donut-only vs Donut + Pix2Struct routing** | Does conditional diagram parsing improve grading accuracy? |
| **Zero-shot vs fine-tuned extraction** | How much does fine-tuning improve on handwritten content? |
| **Prompted LLM grading vs structured grading** | Does structured JSON input improve grading over raw OCR text? |

---

## 10. Current Progress Summary

| Item | Status |
|---|---|
| Paper analysis (Donut + Pix2Struct) | ✅ Complete — strengths, limitations, relevance documented |
| Architecture design | ✅ Complete — 4-stage pipeline with conditional routing |
| Working Donut inference pipeline | ✅ Complete — CPU, ~17-31s/image |
| Verified on real CS exam paper | ✅ Complete — model reads CS content from `image.png` |
| Data strategy with contingency plans | ✅ Complete — 3 scenarios defined |
| Novelty plan | ✅ Complete — task formulation + routing + benchmark |
| Fine-tuning | ⬜ Pending — requires dataset + GPU access |
| Pix2Struct integration | ⬜ Pending — after Donut pipeline works |
| Grading module | ⬜ Pending — after extraction pipeline works |

---

## 11. Fine-Tuning: How It Works

When we are ready to fine-tune, the process is:

**Step 1:** Define custom JSON schema with new special tokens
```
<s_cs_answer> → {"question_id": "Q1", "marks": "2M", "answer_type": "code", 
                  "content": {"text": "...", "code_spans": ["..."]}}
```

**Step 2:** Annotate answer images in `metadata.jsonl` format  

**Step 3:** Fine-tune `donut-base` on our dataset (Colab/Kaggle free GPU)

**Step 4:** The model generates CS-structured JSON instead of receipt JSON

---

*Project #21 | Deep Learning Course | March 2026*
