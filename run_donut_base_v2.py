"""
Run Donut BASE model on image.png with repetition penalty
to prevent degeneration and capture all questions (Q4, Q5, Q6).
"""

import time, json, torch
from transformers import DonutProcessor, VisionEncoderDecoderModel
from PIL import Image

MODEL_ID = "naver-clova-ix/donut-base"
IMAGE_PATH = r"c:\Users\Tanay\Desktop\CS_Answersheets\image.png"
OUTPUT_PATH = r"c:\Users\Tanay\Desktop\CS_Answersheets\donut_base_output_v2.txt"

print("Loading BASE model...")
processor = DonutProcessor.from_pretrained(MODEL_ID)
model = VisionEncoderDecoderModel.from_pretrained(MODEL_ID)
model.eval()

print(f"Loading image: {IMAGE_PATH}")
image = Image.open(IMAGE_PATH).convert("RGB")
print(f"Image size: {image.size}")

task_prompt = "<s_iitcdip>"
decoder_input_ids = processor.tokenizer(
    task_prompt, add_special_tokens=False, return_tensors="pt"
).input_ids

pixel_values = processor(image, return_tensors="pt").pixel_values

print("Running inference with repetition penalty...")
t0 = time.time()

with torch.no_grad():
    outputs = model.generate(
        pixel_values,
        decoder_input_ids=decoder_input_ids,
        max_length=model.decoder.config.max_position_embeddings,
        pad_token_id=processor.tokenizer.pad_token_id,
        eos_token_id=processor.tokenizer.eos_token_id,
        use_cache=True,
        num_beams=1,
        repetition_penalty=1.5,
        no_repeat_ngram_size=3,
    )

elapsed = time.time() - t0

raw_sequence = processor.batch_decode(outputs)[0]
clean_sequence = raw_sequence.replace(processor.tokenizer.eos_token, "").replace(processor.tokenizer.pad_token, "")

try:
    parsed = processor.token2json(clean_sequence)
except:
    parsed = clean_sequence

result = f"""Donut BASE Model Inference on image.png (with repetition penalty)
{'=' * 70}
Image: {IMAGE_PATH}
Image size: {image.size}
Model: {MODEL_ID} (BASE - pretrained, not finetuned)
Task: Text Reading (pretraining task)
Generation params: repetition_penalty=1.5, no_repeat_ngram_size=3
Inference time: {elapsed:.1f}s

Raw token sequence:
{raw_sequence}

Cleaned sequence:
{clean_sequence}

Parsed output:
{json.dumps(parsed, indent=2, ensure_ascii=False) if isinstance(parsed, (dict, list)) else parsed}
"""

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(result)

print(result)
print(f"\nOutput saved to {OUTPUT_PATH}")
