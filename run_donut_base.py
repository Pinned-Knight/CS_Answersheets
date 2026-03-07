"""
Run Donut BASE model (not CORD-finetuned) on image.png
Uses the text reading pretraining task.
"""

import time, json, torch
from transformers import DonutProcessor, VisionEncoderDecoderModel
from PIL import Image

MODEL_ID = "naver-clova-ix/donut-base"
IMAGE_PATH = r"c:\Users\Tanay\Desktop\CS_Answersheets\image.png"
OUTPUT_PATH = r"c:\Users\Tanay\Desktop\CS_Answersheets\donut_base_output.txt"

print("Loading BASE model (not CORD)...")
processor = DonutProcessor.from_pretrained(MODEL_ID)
model = VisionEncoderDecoderModel.from_pretrained(MODEL_ID)
model.eval()

print(f"Loading image: {IMAGE_PATH}")
image = Image.open(IMAGE_PATH).convert("RGB")
print(f"Image size: {image.size}")

print("Running inference (text reading task)...")
t0 = time.time()

# Base model uses text reading task prompt
task_prompt = "<s_iitcdip>"
decoder_input_ids = processor.tokenizer(
    task_prompt, add_special_tokens=False, return_tensors="pt"
).input_ids

pixel_values = processor(image, return_tensors="pt").pixel_values

with torch.no_grad():
    outputs = model.generate(
        pixel_values,
        decoder_input_ids=decoder_input_ids,
        max_length=model.decoder.config.max_position_embeddings,
        pad_token_id=processor.tokenizer.pad_token_id,
        eos_token_id=processor.tokenizer.eos_token_id,
        use_cache=True,
        num_beams=1,
    )

elapsed = time.time() - t0

# Decode
raw_sequence = processor.batch_decode(outputs)[0]
clean_sequence = raw_sequence.replace(processor.tokenizer.eos_token, "").replace(processor.tokenizer.pad_token, "")

# Try to parse as JSON, fallback to raw text
try:
    parsed = processor.token2json(clean_sequence)
except:
    parsed = clean_sequence

result = f"""Donut BASE Model Inference on image.png
{'=' * 60}
Image: {IMAGE_PATH}
Image size: {image.size}
Model: {MODEL_ID} (BASE - pretrained, not finetuned)
Task: Text Reading (pretraining task)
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
