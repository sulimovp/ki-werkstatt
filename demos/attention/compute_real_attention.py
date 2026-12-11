"""Berechnet echte Aufmerksamkeitsgewichte mit einem lokalen Transformer (Standard: GPT-2).

Verwendung in einer lokalen Python-Umgebung mit installiertem torch und transformers
(ohne automatische Downloads; --allow-download erlaubt optional den Abruf aus dem Netz):
    python demos/attention/compute_real_attention.py
    python demos/attention/compute_real_attention.py --model gpt2

Das Skript ist wiederaufsetzbar: fertig berechnete Einheiten mit gleicher Konfiguration
werden uebersprungen, Dateien werden atomar geschrieben, und pro Einheit wird eine
zeitgestempelte Fortschrittszeile ausgegeben.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

DEFAULT_MODEL_ID = os.environ.get("ATTENTION_MODEL", "gpt2")
HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "real_attention.json"
OUT_JS = HERE / "real_attention_data.js"

RULE_TEXT = "Rule: move the queen first."
QUESTION_TEXT = " Answer: move the"

SCENARIOS = [
    {
        "id": "ballast_0",
        "kind": "dilution",
        "label": "0 Nachrichten Ballast (frischer Chat)",
        "ballast_text": "",
        "text": RULE_TEXT + QUESTION_TEXT,
        "target_word": " queen",
    },
    {
        "id": "ballast_1",
        "kind": "dilution",
        "label": "1 unverwandte Nachricht dazwischen",
        "ballast_text": " Note: rain in Zurich tomorrow. Buy milk, bread, apples.",
        "text": RULE_TEXT + " Note: rain in Zurich tomorrow. Buy milk, bread, apples." + QUESTION_TEXT,
        "target_word": " queen",
    },
    {
        "id": "ballast_2",
        "kind": "dilution",
        "label": "3 unverwandte Nachrichten dazwischen",
        "ballast_text": (
            " Note: rain in Zurich tomorrow. Buy milk, bread, apples."
            " Call Lukas at five about the train ticket."
            " Read chapter four before Friday. Check bus schedule and bring keys."
        ),
        "text": (
            RULE_TEXT
            + " Note: rain in Zurich tomorrow. Buy milk, bread, apples."
            + " Call Lukas at five about the train ticket."
            + " Read chapter four before Friday. Check bus schedule and bring keys."
            + QUESTION_TEXT
        ),
        "target_word": " queen",
    },
    {
        "id": "ballast_3",
        "kind": "dilution",
        "label": "5 unverwandte Nachrichten dazwischen",
        "ballast_text": (
            " Note: rain in Zurich tomorrow. Buy milk, bread, apples."
            " Call Lukas at five about the train ticket."
            " Read chapter four before Friday. Check bus schedule and bring keys."
            " Meeting moved to room three. Pack lunch, charger, notebook, umbrella, and sports shoes for Monday morning."
        ),
        "text": (
            RULE_TEXT
            + " Note: rain in Zurich tomorrow. Buy milk, bread, apples."
            + " Call Lukas at five about the train ticket."
            + " Read chapter four before Friday. Check bus schedule and bring keys."
            + " Meeting moved to room three. Pack lunch, charger, notebook, umbrella, and sports shoes for Monday morning."
            + QUESTION_TEXT
        ),
        "target_word": " queen",
    },
    {
        "id": "de_subwords",
        "kind": "sentence",
        "label": "Deutscher Satz in GPT-2 (zeigt echte Teilwort-Tokens)",
        "ballast_text": "",
        "text": "Der Turm greift die Dame an, weil sie frei ist.",
        "target_word": " Dame",
    },
]


def config_fingerprint(model_id: str, scenarios: list[dict]) -> str:
    payload = json.dumps({"model_id": model_id, "scenarios": scenarios}, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def log_progress(done: int, total: int, elapsed_s: float, unit_id: str, detail: str) -> None:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"{ts} | {done}/{total} | elapsed={elapsed_s:.2f}s | unit={unit_id} | {detail}", flush=True)


def load_existing(path: Path, expected_hash: str, model_id: str) -> dict:
    if not path.exists():
        return {"model_id": model_id, "config_hash": expected_hash, "param_count_m": None, "units": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("config_hash") == expected_hash and isinstance(data.get("units"), dict):
            return {
                "model_id": data.get("model_id", model_id),
                "config_hash": expected_hash,
                "param_count_m": data.get("param_count_m"),
                "units": data["units"],
            }
    except Exception:
        pass
    return {"model_id": model_id, "config_hash": expected_hash, "param_count_m": None, "units": {}}


def save_outputs(state: dict, param_count_m: float | None = None) -> None:
    resolved_params = param_count_m if param_count_m is not None else state.get("param_count_m")
    if resolved_params is not None:
        state["param_count_m"] = round(float(resolved_params), 1)
    ordered = [state["units"][sc["id"]] for sc in SCENARIOS if sc["id"] in state["units"]]
    note = f"{state['model_id']} (lokal offline berechnet"
    if state.get("param_count_m") is not None:
        note += f", {state['param_count_m']:.0f}M Parameter"
    note += ")"
    out_doc = {
        "model_id": state["model_id"],
        "param_count_m": state.get("param_count_m"),
        "model_note": note,
        "config_hash": state["config_hash"],
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "completed_count": len(ordered),
        "total_count": len(SCENARIOS),
        "units": state["units"],
        "scenarios": ordered,
    }
    json_text = json.dumps(out_doc, ensure_ascii=False, indent=2) + "\n"
    atomic_write_text(OUT_JSON, json_text)
    js_text = "// Automatisch erzeugt von compute_real_attention.py (Offline-Kopie von real_attention.json)\n"
    js_text += "window.REAL_ATTENTION_DATA = " + json_text.strip() + ";\n"
    atomic_write_text(OUT_JS, js_text)


def compute_unit(model, tokenizer, scenario: dict) -> dict:
    import torch

    ids = tokenizer.encode(scenario["text"])
    tokens = [tokenizer.decode([tid]) for tid in ids]
    rule_len = len(tokenizer.encode(RULE_TEXT))
    q_len = len(tokenizer.encode(QUESTION_TEXT))

    with torch.no_grad():
        outputs = model(torch.tensor([ids]), output_attentions=True)

    attns = torch.stack([layer[0] for layer in outputs.attentions], dim=0)
    n_layers, n_heads, seq_len, _ = attns.shape
    all_mean = attns.mean(dim=(0, 1))
    last_row = [round(float(x), 5) for x in all_mean[-1].tolist()]

    probs = torch.softmax(outputs.logits[0, -1], dim=-1)
    target_ids = tokenizer.encode(scenario["target_word"])
    p_target = round(float(probs[target_ids[0]].item()), 4)

    target_needle = scenario["target_word"].strip().lower()
    target_idx = next((i for i, t in enumerate(tokens) if target_needle in t.lower()), 0)

    if scenario["kind"] == "dilution":
        ballast_start = rule_len
        ballast_end = seq_len - q_len
        w_rule = round(sum(last_row[:ballast_start]), 4)
        w_ballast = round(sum(last_row[ballast_start:ballast_end]), 4)
        w_question = round(sum(last_row[ballast_end:]), 4)
        w_target = round(last_row[target_idx], 4)
        matrix_mean = None
    else:
        w_rule = 0.0
        w_ballast = 0.0
        w_question = 0.0
        w_target = round(last_row[target_idx], 4)
        matrix_mean = [[round(float(v), 5) for v in row] for row in all_mean.tolist()]

    return {
        "id": scenario["id"],
        "kind": scenario["kind"],
        "label": scenario["label"],
        "text": scenario["text"],
        "tokens": tokens,
        "n_tokens": seq_len,
        "n_layers": n_layers,
        "n_heads": n_heads,
        "rule_token_count": rule_len if scenario["kind"] == "dilution" else 0,
        "question_token_count": q_len if scenario["kind"] == "dilution" else 0,
        "target_index": target_idx,
        "target_token": tokens[target_idx],
        "weight_rule": w_rule,
        "weight_ballast": w_ballast,
        "weight_question": w_question,
        "weight_target": w_target,
        "prob_next_target": p_target,
        "last_token_weights": last_row,
        "matrix_mean": matrix_mean,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute real local transformer attention weights.")
    parser.add_argument("--model", default=DEFAULT_MODEL_ID, help="Hugging Face model id or local path (default: env ATTENTION_MODEL or gpt2).")
    parser.add_argument("--allow-download", action="store_true", help="Allow downloading model weights if not present in the local Hugging Face cache.")
    parser.add_argument("--force", action="store_true", help="Ignore existing cache and recompute all units.")
    parser.add_argument("--sleep-between", type=float, default=0.0, help="Pause between units (kill-resume test).")
    args = parser.parse_args()

    t0 = time.monotonic()
    cfg_hash = config_fingerprint(args.model, SCENARIOS)
    state = (
        {"model_id": args.model, "config_hash": cfg_hash, "units": {}}
        if args.force
        else load_existing(OUT_JSON, cfg_hash, args.model)
    )

    total = len(SCENARIOS)
    pending = [sc for sc in SCENARIOS if sc["id"] not in state["units"]]
    if not pending:
        for i, sc in enumerate(SCENARIOS, 1):
            u = state["units"][sc["id"]]
            log_progress(i, total, time.monotonic() - t0, sc["id"], f"SKIP cached toks={u['n_tokens']} w_rule={u['weight_rule']}")
        save_outputs(state)
        return 0

    from transformers import AutoModelForCausalLM, AutoTokenizer

    local_only = not args.allow_download
    tokenizer = AutoTokenizer.from_pretrained(args.model, local_files_only=local_only)
    model = AutoModelForCausalLM.from_pretrained(args.model, local_files_only=local_only, attn_implementation="eager")
    model.eval()
    param_count_m = sum(p.numel() for p in model.parameters()) / 1e6

    for idx, sc in enumerate(SCENARIOS, 1):
        if sc["id"] in state["units"]:
            u = state["units"][sc["id"]]
            log_progress(idx, total, time.monotonic() - t0, sc["id"], f"SKIP cached toks={u['n_tokens']} w_rule={u['weight_rule']}")
            continue

        unit_res = compute_unit(model, tokenizer, sc)
        state["units"][sc["id"]] = unit_res
        save_outputs(state, param_count_m=param_count_m)
        log_progress(
            idx,
            total,
            time.monotonic() - t0,
            sc["id"],
            f"DONE toks={unit_res['n_tokens']} w_rule={unit_res['weight_rule']} "
            f"w_ballast={unit_res['weight_ballast']} w_target={unit_res['weight_target']} p_next={unit_res['prob_next_target']}",
        )
        if args.sleep_between > 0 and idx < total:
            time.sleep(args.sleep_between)

    return 0


if __name__ == "__main__":
    sys.exit(main())
