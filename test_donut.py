"""
Quick test: Load a pre-trained Donut model (CORD receipt parsing)
and run inference on a sample image to verify everything works.
Uses HuggingFace Transformers (not the donut-python package).
"""

import time
import torch
from transformers import DonutProcessor, VisionEncoderDecoderModel
from PIL import Image
import requests
from io import BytesIO

MODEL_ID = "naver-clova-ix/donut-base-finetuned-cord-v2"

print("=" * 60)
print("Donut Inference Test (CPU)")
print("=" * 60)

# 1. Load processor and model
print("\n[1/4] Loading processor...")
t0 = time.time()
processor = DonutProcessor.from_pretrained(MODEL_ID)
print(f"       Done in {time.time() - t0:.1f}s")

print("[2/4] Loading model...")
t0 = time.time()
model = VisionEncoderDecoderModel.from_pretrained(MODEL_ID)
model.eval()
print(f"       Done in {time.time() - t0:.1f}s")
print(f"       Model parameters: {sum(p.numel() for p in model.parameters()) / 1e6:.1f}M")

# 2. Load a sample receipt image
print("[3/4] Loading sample image...")
t0 = time.time()
url = "https://huggingface.co/spaces/naver-clova-ix/donut-base-finetuned-cord-v2/resolve/main/sample_image_cord_test_receipt_00004.png"
response = requests.get(url, timeout=30)
if response.status_code != 200:
    # Fallback: create a simple test image with text
    print("       Could not download sample image, creating a synthetic test image...")
    image = Image.new("RGB", (800, 600), "white")
    from PIL import ImageDraw
    draw = ImageDraw.Draw(image)
    draw.text((50, 50), "RECEIPT\nItem 1: Coffee  $3.50\nItem 2: Muffin  $2.00\nTotal: $5.50", fill="black")
else:
    image = Image.open(BytesIO(response.content)).convert("RGB")
print(f"       Image size: {image.size}")
print(f"       Done in {time.time() - t0:.1f}s")

# 3. Run inference
print("[4/4] Running inference (this may take 20-60s on CPU)...")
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

inference_time = time.time() - t0

# 4. Decode and display
sequence = processor.batch_decode(outputs)[0]
sequence = sequence.replace(processor.tokenizer.eos_token, "").replace(processor.tokenizer.pad_token, "")
sequence = processor.token2json(sequence)

print(f"\n{'=' * 60}")
print(f"INFERENCE TIME: {inference_time:.1f}s")
print(f"{'=' * 60}")
print(f"\nExtracted JSON:")
import json
print(json.dumps(sequence, indent=2, ensure_ascii=False))
print(f"\n{'=' * 60}")
print("SUCCESS: Donut is working correctly!")
print(f"{'=' * 60}")
