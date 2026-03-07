Automated Grading of Handwritten CS Answer Scripts
Proposed Architecture: Structured Multimodal Extraction → Fine-Tuned LLM Grading

------------------------------------------------------------

1. Problem Statement
CS answer scripts contain natural language explanations, pseudocode, mathematical
expressions, code snippets, and diagrams (e.g., Gantt charts, trees, graphs). Manual grading
is slow, inconsistent, and subjective. Traditional OCR + LLM pipelines struggle with noisy
handwriting, mixed layouts, and diagram understanding.

Goal: Build a robust end-to-end pipeline that extracts structured content from handwritten
answer sheets and performs rubric-aligned grading with justification.

2. Core Research Idea
Instead of directly grading OCR text with a large LLM, we decompose the problem into two
stages:

Stage 1: Multimodal structured extraction (Donut + Pix2Struct)

Stage 2: Fine-tuned LLM (Qwen) for rubric-conditioned grading

We compare this system against a large zero-shot LLM baseline (Gemini) to evaluate
whether structured extraction + fine-tuning improves grading reliability.

3. System Architecture
Input: Scanned handwritten answer sheet (image)

Branch 1 (Donut): Extracts structured semantic blocks (definition, steps, complexity, code).

Branch 2 (Pix2Struct): Parses diagrams and layout-heavy content.

Outputs are merged into a unified structured JSON representation.

The structured representation + rubric is used to fine-tune Qwen for grading.

4. Structured Representation Format
Example unified representation:

{
  question_id: 3,
  rubric: {definition:2, steps:3, complexity:1, diagram:2},
  extracted_answer: {

    definition: '...',
    steps: [...],
    complexity: 'O(n log n)',
    diagram: {type:'gantt', parsed_structure:...}
  }
}

5. Fine-Tuning Qwen for Grading
Training Data Format:

Input: [RUBRIC] + [STRUCTURED REPRESENTATION]

Output: Marks per rubric item + justification + total score

Loss: Combination of rubric classification loss and total score regression loss.

6. Baseline Comparison (Gemini)
We evaluate a large zero-shot LLM (Gemini) under two conditions:

1. Raw OCR input

2. Structured extracted input

This allows us to measure the benefit of structured extraction and domain-specific fine-
tuning.

7. Evaluation Metrics
Grading Accuracy: Mean Absolute Error (MAE)

Rubric F1 Score per component

Agreement with Human Grader (Cohen's Kappa)

Robustness under noisy handwriting conditions

8. Research Contributions
1. Multimodal structured extraction for handwritten CS answers.

2. Rubric-conditioned fine-tuning of a domain LLM (Qwen).

3. Controlled comparison against large zero-shot LLM.

4. Diagram-aware grading pipeline.

5. Explainable grading via structured intermediate representation.

9. Future Extensions
Multi-view training using Donut and Pix2Struct outputs separately.

Semi-supervised labeling for scalability.

Deployment as an educational AI tool.
