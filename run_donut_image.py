"""
Run Donut (CORD receipt model) on image.png and save output.
"""

import time, json, torch
from transformers import DonutProcessor, VisionEncoderDecoderModel
from PIL import Image

MODEL_ID = "naver-clova-ix/donut-base-finetuned-cord-v2"
IMAGE_PATH = r"c:\Users\Tanay\Desktop\CS_Answersheets\image.png"
OUTPUT_PATH = r"c:\Users\Tanay\Desktop\CS_Answersheets\donut_output.txt"

print("Loading model...")
processor = DonutProcessor.from_pretrained(MODEL_ID)
model = VisionEncoderDecoderModel.from_pretrained(MODEL_ID)
model.eval()

print(f"Loading image: {IMAGE_PATH}")
image = Image.open(IMAGE_PATH).convert("RGB")
print(f"Image size: {image.size}")

print("Running inference...")
t0 = time.time()

task_prompt = "<s_cord-v2>"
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
parsed_json = processor.token2json(clean_sequence)

# Build output
result = f"""Donut Inference on image.png
{'=' * 60}
Image: {IMAGE_PATH}
Image size: {image.size}
Model: {MODEL_ID}
Inference time: {elapsed:.1f}s

Raw token sequence:
{raw_sequence}

Cleaned sequence:
{clean_sequence}

Parsed JSON:
{json.dumps(parsed_json, indent=2, ensure_ascii=False)}
"""

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(result)

print(result)
print(f"\nOutput saved to {OUTPUT_PATH}")
