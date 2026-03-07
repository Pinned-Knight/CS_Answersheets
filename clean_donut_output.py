import argparse
import json
import re
import unicodedata
from pathlib import Path


def extract_text_sequence(file_text: str) -> str:
    # Prefer the JSON-parsed text sequence for cleaner escaping.
    parsed_marker = "Parsed output:"
    if parsed_marker in file_text:
        parsed_part = file_text.split(parsed_marker, 1)[1].strip()
        try:
            parsed_json = json.loads(parsed_part)
            if isinstance(parsed_json, dict) and "text_sequence" in parsed_json:
                return str(parsed_json["text_sequence"])
        except Exception:
            pass

    # Fallback to cleaned sequence block.
    cleaned_marker = "Cleaned sequence:"
    parsed_marker = "Parsed output:"
    if cleaned_marker in file_text and parsed_marker in file_text:
        block = file_text.split(cleaned_marker, 1)[1].split(parsed_marker, 1)[0]
        return block.strip()

    return file_text


def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)

    # Common cleanup for noisy decoding artifacts.
    replacements = {
        "<unk>": "?",
        " forthe ": " for the ",
        " what 1s ": " what is ",
        " condiction ": " condition ",
        " following code sinipper": " following code snippet",
        " using LTL express ": " using LTL express ",
        " U sing ": " Using ",
        " LTl ": " LTL ",
        " CFL ": " CTL ",
        " TLL ": " LTL ",
        " TTLCTC ": " CTL ",
        " boids ": " holds ",
        " slare ": " state ",
    }
    for old, new in replacements.items():
        text = text.replace(old, new)

    # Remove unusual non-ascii symbols that typically come from OCR corruption.
    text = re.sub(r"[^\x09\x0A\x0D\x20-\x7E]", " ", text)

    # Collapse long punctuation runs and whitespace noise.
    text = re.sub(r"(\s*\.\s*){4,}", " ... ", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


def extract_question_blocks(text: str) -> dict:
    # Match starts like "4. ", "5. ", "6. " with word boundary safety.
    starts = {}
    for q in ("4", "5", "6"):
        m = re.search(rf"\b{q}\.\s", text)
        if m:
            starts[q] = m.start()

    if not starts:
        return {}

    ordered = sorted(starts.items(), key=lambda kv: kv[1])
    blocks = {}

    for i, (q, idx) in enumerate(ordered):
        end = ordered[i + 1][1] if i + 1 < len(ordered) else len(text)
        blocks[f"Q{q}"] = text[idx:end].strip()

    return blocks


def build_summary(blocks: dict) -> dict:
    summary = {
        "questions_found": sorted(blocks.keys()),
        "coverage": {f"Q{n}": (f"Q{n}" in blocks) for n in (4, 5, 6)},
        "char_counts": {k: len(v) for k, v in blocks.items()},
    }

    if "Q6" in blocks:
        q6 = blocks["Q6"].lower()
        summary["q6_signals"] = {
            "mentions_ltl": "ltl" in q6,
            "mentions_ctl": "ctl" in q6,
            "mentions_state_diagram": ("state transition" in q6 or "diagram" in q6),
            "mentions_subparts": any(x in q6 for x in [" a ", " b ", " c ", " d ", " e "]),
        }

    return summary


def save_outputs(input_path: Path, normalized_text: str, blocks: dict, summary: dict) -> tuple[Path, Path]:
    stem = input_path.stem
    out_txt = input_path.with_name(f"{stem}_cleaned_extracted.txt")
    out_json = input_path.with_name(f"{stem}_cleaned_extracted.json")

    lines = []
    lines.append("Donut Output Cleanup Report")
    lines.append("=" * 80)
    lines.append(f"Source file: {input_path}")
    lines.append("")
    lines.append("Summary:")
    lines.append(json.dumps(summary, indent=2))
    lines.append("")
    lines.append("Normalized full text:")
    lines.append(normalized_text)
    lines.append("")

    for q in ("Q4", "Q5", "Q6"):
        lines.append("-" * 80)
        lines.append(f"{q} block")
        lines.append("-" * 80)
        lines.append(blocks.get(q, "NOT FOUND"))
        lines.append("")

    out_txt.write_text("\n".join(lines), encoding="utf-8")
    out_json.write_text(
        json.dumps(
            {
                "summary": summary,
                "normalized_text": normalized_text,
                "blocks": blocks,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    return out_txt, out_json


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean and extract Q4/Q5/Q6 from Donut output text file.")
    parser.add_argument(
        "input_file",
        nargs="?",
        default="donut_base_output_v2.txt",
        help="Path to donut output file (default: donut_base_output_v2.txt)",
    )
    args = parser.parse_args()

    input_path = Path(args.input_file).resolve()
    raw = input_path.read_text(encoding="utf-8", errors="replace")

    seq = extract_text_sequence(raw)
    normalized = normalize_text(seq)
    blocks = extract_question_blocks(normalized)
    summary = build_summary(blocks)

    out_txt, out_json = save_outputs(input_path, normalized, blocks, summary)

    print("Cleanup complete")
    print(f"Input : {input_path}")
    print(f"Output: {out_txt}")
    print(f"Output: {out_json}")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
