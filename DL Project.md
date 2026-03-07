             **Prior Work: Research Paper Summaries**  
         Project 21: Automated Grading of Handwritten CS Answer Scripts

**Paper 1: Donut — Document Understanding Transformer without OCR** 

**Problem Being Solved**

Traditional document understanding pipelines require an external OCR engine as a prerequisite step. This creates several issues: OCR errors propagate through the downstream model, the pipeline has increased engineering complexity and computational cost, and OCR systems are not jointly optimised with the understanding module. Donut proposes to eliminate OCR entirely by learning to read and understand documents end-to-end from raw pixels.

   
**Key Design Choices**

 **Architecture**

•        Image encoder: Swin Transformer \- processes the document image as a grid of patches, building a hierarchical feature map well-suited for high-resolution document images.

•        Text decoder: BART-style autoregressive transformer \- generates structured output tokens (e.g., JSON or key-value pairs) directly from visual features.

•        No OCR module at inference time \- all text recognition happens implicitly within the encoder-decoder stack.

  **Pretraining Objective**

•        Donut is pretrained on synthetically rendered document images (IIT-CDIP-style) where the ground truth is the OCR transcript of the rendered text.

•        The model learns to map pixel patches to token sequences, internalising reading ability as part of visual feature learning.

•        This is a self-supervised objective requiring no human annotation \- only raw document images and their rendered text.

  **Finetuning**

•        Downstream tasks are cast as sequence generation problems. The decoder is prompted with a task token (e.g., \<s\_docvqa\>, \<s\_cord\>) and generates a structured output (JSON, yes/no, free text).

•        Works for Document VQA, information extraction (receipts, forms), and document classification without any task-specific architectural changes.

   
**Key Limitations**

•        Performance degrades on extremely high-resolution or text-dense images; long documents require cropping or chunking.

•        Structural layout reasoning (tables, diagrams, spatial relationships) is limited \- the model reads text sequentially but does not deeply parse visual structure.

•        Pretraining data is synthetically rendered, creating a domain gap when dealing with real handwritten documents.

•        Diagram understanding (e.g., Gantt charts, flowcharts, trees) is outside the scope of Donut's design.

   
**Performance Highlights**

 

| Task | Metric | Donut Score | Prior SotA (OCR-based) |
| :---: | :---: | :---: | :---: |
| DocVQA | ANLS | 67.5 | 84.7 (UDOP, with OCR) |
| CORD (Receipt) | F1 | 91.6 | \~90 (OCR pipeline) |
| RVL-CDIP (Classification) | Accuracy | 95.3% | \~96% (OCR pipeline) |
| TicketBench | TED | Competitive | Pipelined methods |

 

Donut achieves competitive performance to OCR-based pipelines while being significantly simpler \- no external OCR component, no bounding box annotations, and a unified architecture across tasks.

   
**Why Donut is Used in Our Project**

•        Donut handles the global semantic extraction stage of our pipeline \- identifying definition blocks, algorithm steps, complexity notation, and code fragments from handwritten CS answer sheets.

•        Its OCR-free design is particularly beneficial for handwriting, where commercial OCR systems are brittle.

•        The structured JSON generation capability aligns directly with our need to produce a canonical structured representation per answer before grading.

•        We intend to fine-tune Donut on a small benchmark dataset of CS answer scripts annotated with rubric-aligned structured labels.

 

 

**Paper 2: Pix2Struct \- Screenshot Parsing as Pretraining for Visual Language Understanding** 

**Problem Being Solved**

Visually-situated language \- where text and visual elements are inseparable (diagrams, infographics, user interfaces, charts, documents) \- is poorly handled by models that treat text and images as separate modalities. Prior models relied on domain-specific pipelines: OCR for documents, Android view hierarchies for UIs, diagram parsing tools for figures. Pix2Struct proposes a single pretrained pixel-to-text model capable of transferring to all these domains without any domain-specific components.

   
**Key Design Choices**

###  **Novel Pretraining Objective: Screenshot Parsing**

•        The model is trained to predict a simplified HTML parse of a masked screenshot of a web page \- given a screenshot with 50% of text regions masked out, generate the full HTML DOM tree of the visible subtree.

•        This single objective subsumes multiple classical pretraining signals simultaneously:

1) **OCR:** Recovering unmasked text from the screenshot.  
2) **Masked Language Modelling:** Recovering masked text using surrounding visual context.  
3) **Image Captioning:** Recovering alt-text for images embedded in the page.  
   •        Pretraining data: 80M screenshot-HTML pairs crawled from URLs in the C4 corpus \-    large-scale, diverse, and naturally multimodal.

  **Variable-Resolution Input Representation**

•        Standard Vision Transformers (ViTs) rescale all input images to a fixed resolution (e.g., 224×224), which distorts the aspect ratio of documents, figures, and UIs \- a critical failure mode for reading-heavy tasks.

•        Pix2Struct instead scales the input image up or down to extract the maximum number of fixed-size patches that fit within a given sequence length budget, preserving the true aspect ratio.

•        2D absolute positional embeddings are used to allow the model to handle variable resolutions at inference time without retraining.

  **Finetuning Strategy**

•        For VQA tasks, the question is rendered directly as a text header on top of the input image, so the model processes both through a single visual modality \- no separate text encoder needed.

•        For captioning, the input image is used directly. For bounding-box tasks, boxes are drawn on the image itself.

•        This unified strategy simplifies multi-task adaptation and avoids modality alignment problems.

 **Curriculum Learning (Warmup Stage)**

•        Before the screenshot parsing objective, the model undergoes a warmup stage of learning to read plain text rendered with random fonts and colours \- stabilising training and improving convergence.

   
**Key Limitations**

•        Performance on text-dense documents (e.g., DocVQA) still lags behind OCR-based pipelines that use dedicated text encoders \- visual representation alone does not yet match explicit text extraction for very dense, small-font text.

•        High-resolution inference is computationally expensive; longer sequence lengths dramatically increase memory and compute requirements.

•        Pretraining on web screenshots introduces a distribution shift when applied to hand-drawn or hand-written content such as student answer scripts.

   
**Performance Highlights**

 

| Task | Domain | Pix2Struct-Large | Previous Visual SotA (Donut) |
| :---: | :---: | :---: | :---: |
| ChartQA | Illustrations | 58.6 (RA) | 41.8 |
| AI2D (Science Diagrams) | Illustrations | 42.1 (EM) | 30.8 |
| DocVQA | Documents | 76.6 (ANLS) | 67.5 |
| InfographicVQA | Documents | 40.0 (ANLS) | 11.6 |
| Screen2Words | User Interfaces | 109.4 (CIDEr) | 56.4 |
| Widget Captioning | User Interfaces | 136.7 (CIDEr) | 127.4 |

 

Pix2Struct achieves state-of-the-art results on 6 out of 9 benchmarks, outperforming all prior pixel-only methods. The gains are especially dramatic on low-resource domains like UIs and illustrations where diagram structure matters most. 

## **Why Pix2Struct is Used in Our Project**

•        Pix2Struct handles layout-heavy and diagram-heavy parsing in our Stage 1 \- specifically Gantt charts (OS scheduling), binary trees (data structures), flowcharts (algorithms), and tabular layouts.

•        Its variable-resolution input is critical: CS answer scripts have wildly varying aspect ratios (a single-line answer vs. a full-page diagram), and fixed-resolution rescaling would destroy diagram fidelity.

•        The screenshot parsing pretraining instills sensitivity to spatial structure and layout \- directly transferable to parsing structured diagrams in handwritten exam answers.

•        In our architecture, Pix2Struct operates in parallel with Donut: Donut extracts textual content, Pix2Struct extracts diagram structure. Both outputs are merged in the Structured Representation Layer before grading.

 

 

 

# **Comparative Summary: Donut vs. Pix2Struct in Our Pipeline**

 

| Aspect | Donut | Pix2Struct |
| :---- | :---- | :---- |
| **Architecture** | Swin Encoder \+ BART Decoder | ViT Encoder (var-res) \+ T5-style Decoder |
| **Pretraining** | Synthetic OCR on rendered docs | HTML parse of masked web screenshots |
| **Input Handling** | Fixed resolution (Swin patches) | Variable-resolution (aspect-ratio preserving) |
| **Strengths** | Dense text, global semantic structure | Spatial layout, diagrams, charts, UIs |
| **Limitations** | Weak on diagrams/layout | Expensive at high resolution |
| **Role in Our System** | Extract text, steps, complexity, code | Parse Gantt charts, trees, flowcharts |

 

**Key Limitations Relevant to Our Project Scope** 

###  **Why neither model alone is sufficient for CS answer grading:**

•        Donut was pretrained on synthetically rendered documents \- not handwritten content. We expect performance degradation on noisy cursive handwriting, and plan to mitigate this through fine-tuning on a small annotated CS answer dataset.

•        Pix2Struct was pretrained on web screenshots \- which are clean, digital-native. Hand-drawn diagrams (rough pencil Gantt charts, hastily sketched trees) will require domain adaptation.

•        Neither model was designed for rubric-conditioned grading \- they extract structure but do not evaluate correctness. This gap motivates our Stage 2 (Qwen fine-tuning).

•        Both models have quadratic or near-quadratic complexity at high resolutions. For long multi-page scripts, we will need to implement page-level segmentation and chunking before passing to the model.

