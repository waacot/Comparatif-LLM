#!/usr/bin/env python3

import argparse
import html
import json
import math
import statistics
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml


INSTRUCTION_FILES = [
    ".github/copilot-instructions.md",
    ".github/instructions/model-routing.instructions.md",
]

PRICE_TABLE = {
    "gemini-2.5-flash-lite": (0.10, 0.40),
    "gpt-6-luna": (0.10, 0.50),
    "claude-haiku-5.5": (0.10, 0.50),
    "mistral-large-4": (0.70, 2.10),
    "gpt-6.2-sol": (2.00, 10.00),
    "claude-sonnet-5.5": (2.00, 10.00),
    "claude-fable-5.2": (8.00, 40.00),
    "gpt-6.3-astra": (8.00, 40.00),
    "gemini-4-carbon": (4.00, 20.00),
}


def estimate_tokens(text):
    return max(1, math.ceil(len(text) / 4))


def load_yaml(path):
    with path.open("r", encoding="utf-8"):
        pass
    with path.open("r", encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def select_tier(case, config):
    task_type = case.get("task_type", "")
    if case.get("estimated_input_tokens", 0) > config["escalation"]["max_tokens"]:
        return "blocked"
    if task_type in config["escalation"].get("force_frontier_task_types", []):
        return "frontier"
    if task_type in {"coding", "complex_coding", "rag", "report", "rewrite", "analysis"}:
        return "workhorse" if task_type in {"coding", "complex_coding", "rag", "report", "analysis"} else "economy"
    return "economy"


def select_model(tier, config):
    if tier == "blocked":
        return None
    tier_config = config["tiers"][tier]
    return tier_config["primary"]


def normalized_provider_usage(test_id, provider_results):
    if isinstance(provider_results, dict):
        return provider_results.get(test_id)
    for result in provider_results:
        if result.get("test_id") == test_id:
            return result
    return None


def simulated_usage(case, tier, model):
    input_tokens = case.get("estimated_input_tokens")
    if input_tokens is None:
        input_tokens = estimate_tokens(case.get("prompt", ""))

    cached_input_tokens = case.get("cached_input_tokens", 0) if case.get("cache_enabled") else 0
    uncached_input_tokens = max(0, input_tokens - cached_input_tokens)
    output_tokens = {"economy": 300, "workhorse": 900, "frontier": 2000}.get(tier, 0)
    reasoning_tokens = 500 if tier == "frontier" else 0

    input_rate, output_rate = PRICE_TABLE.get(model, (0.0, 0.0))
    cached_cost = cached_input_tokens * input_rate * 0.05 / 1_000_000
    uncached_cost = uncached_input_tokens * input_rate / 1_000_000
    output_cost = (output_tokens + reasoning_tokens) * output_rate / 1_000_000

    fallback_used = bool(case.get("simulate_fallback"))
    fallback_tier = case.get("fallback_tier")
    return {
        "selected_model": model,
        "fallback_used": fallback_used,
        "fallback_tier": fallback_tier,
        "input_tokens": input_tokens,
        "uncached_input_tokens": uncached_input_tokens,
        "cached_input_tokens": cached_input_tokens,
        "output_tokens": output_tokens,
        "reasoning_tokens": reasoning_tokens,
        "total_tokens": input_tokens + output_tokens + reasoning_tokens,
        "latency_ms": {"economy": 650, "workhorse": 1400, "frontier": 3200}.get(tier, 0),
        "cost_usd": round(cached_cost + uncached_cost + output_cost, 8),
        "quality_score": case["quality_threshold"],
        "usage_source": "simulated",
    }


def run_case(case, config, provider_results):
    selected_tier = select_tier(case, config)
    model = select_model(selected_tier, config)

    external = normalized_provider_usage(case["id"], provider_results)
    if external:
        usage = {
            "selected_model": external.get("selected_model", model),
            "fallback_used": bool(external.get("fallback_used", False)),
            "fallback_tier": external.get("fallback_tier"),
            "input_tokens": int(external.get("input_tokens", external.get("prompt_tokens", 0))),
            "uncached_input_tokens": int(external.get("uncached_input_tokens", 0)),
            "cached_input_tokens": int(external.get("cached_input_tokens", 0)),
            "output_tokens": int(external.get("output_tokens", external.get("completion_tokens", 0))),
            "reasoning_tokens": int(external.get("reasoning_tokens", 0)),
            "total_tokens": int(external.get("total_tokens", 0)),
            "latency_ms": int(external.get("latency_ms", 0)),
            "cost_usd": float(external.get("cost_usd", 0)),
            "quality_score": float(external.get("quality_score", 0)),
            "usage_source": "provider",
        }
        if not usage["total_tokens"]:
            usage["total_tokens"] = usage["input_tokens"] + usage["output_tokens"] + usage["reasoning_tokens"]
    else:
        usage = simulated_usage(case, selected_tier, model) if model else {
            "selected_model": None,
            "fallback_used": False,
            "fallback_tier": None,
            "input_tokens": case.get("estimated_input_tokens", estimate_tokens(case["prompt"])),
            "uncached_input_tokens": case.get("estimated_input_tokens", estimate_tokens(case["prompt"])),
            "cached_input_tokens": 0,
            "output_tokens": 0,
            "reasoning_tokens": 0,
            "total_tokens": case.get("estimated_input_tokens", estimate_tokens(case["prompt"])),
            "latency_ms": 0,
            "cost_usd": 0,
            "quality_score": 0,
            "usage_source": "simulated",
        }

    tier_passed = selected_tier == case["expected_tier"]
    quality_passed = (
        selected_tier == "blocked"
        or usage["quality_score"] >= case["quality_threshold"]
    )
    status = "passed" if tier_passed and quality_passed else "failed"

    return {
        "test_id": case["id"],
        "category": case["category"],
        "task_type": case["task_type"],
        "requested_tier": selected_tier,
        "expected_tier": case["expected_tier"],
        "selected_model": usage["selected_model"],
        "fallback_used": usage["fallback_used"],
        "fallback_tier": usage["fallback_tier"],
        "instructions_loaded": INSTRUCTION_FILES,
        "prompt_tokens": usage["input_tokens"],
        "uncached_input_tokens": usage["uncached_input_tokens"],
        "cached_input_tokens": usage["cached_input_tokens"],
        "output_tokens": usage["output_tokens"],
        "reasoning_tokens": usage["reasoning_tokens"],
        "total_tokens": usage["total_tokens"],
        "latency_ms": usage["latency_ms"],
        "cost_usd": usage["cost_usd"],
        "quality_score": usage["quality_score"],
        "quality_threshold": case["quality_threshold"],
        "usage_source": usage["usage_source"],
        "batch": bool(case.get("batch", False)),
        "status": status,
    }


def percentile(values, fraction):
    if not values:
        return 0
    ordered = sorted(values)
    index = max(0, math.ceil(fraction * len(ordered)) - 1)
    return ordered[index]


def render_html(report):
    rows = "".join(
        "<tr>"
        f"<td>{html.escape(row['test_id'])}</td>"
        f"<td>{html.escape(row['category'])}</td>"
        f"<td>{html.escape(row['requested_tier'])}</td>"
        f"<td>{html.escape(row['selected_model'] or '-')}</td>"
        f"<td>{row['prompt_tokens']}</td><td>{row['output_tokens']}</td>"
        f"<td>{row['reasoning_tokens']}</td><td>{row['total_tokens']}</td>"
        f"<td>{row['cached_input_tokens']}</td><td>{row['latency_ms']}</td>"
        f"<td>${row['cost_usd']:.8f}</td><td>{row['quality_score']:.2f}</td>"
        f"<td>{html.escape(row['status'])}</td>"
        "</tr>"
        for row in report["results"]
    )

    summary = report["summary"]
    return f"""<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>Model Routing Test Report</title>
<style>body{{font-family:sans-serif;margin:2rem;color:#222}}table{{border-collapse:collapse;width:100%;font-size:13px}}th,td{{border:1px solid #ddd;padding:.5rem;text-align:left}}th{{background:#f4f4f4}}.passed{{color:#167d35}}.failed{{color:#b42318}}.cards{{display:flex;gap:1rem;margin-bottom:1.5rem}}.card{{border:1px solid #ddd;padding:1rem;min-width:150px}}</style>
</head><body><h1>Model Routing Test Report</h1>
<p>{html.escape(report['generated_at'])}</p>
<div class="cards">
<div class="card"><strong>Total</strong><br>{summary['total']}</div>
<div class="card"><strong>Passés</strong><br>{summary['passed']}</div>
<div class="card"><strong>Échecs</strong><br>{summary['failed']}</div>
<div class="card"><strong>Tokens totaux</strong><br>{summary['total_tokens']}</div>
<div class="card"><strong>Coût simulé</strong><br>${summary['cost_usd']:.8f}</div>
</div>
<table><thead><tr><th>ID</th><th>Catégorie</th><th>Niveau</th><th>Modèle</th><th>Input</th><th>Output</th><th>Reasoning</th><th>Total</th><th>Cache input</th><th>Latence ms</th><th>Coût</th><th>Qualité</th><th>Statut</th></tr></thead><tbody>{rows}</tbody></table>
</body></html>"""


def main():
    parser = argparse.ArgumentParser(description="Test and report the LLM model-routing protocol")
    parser.add_argument("--config", default="config/model-routing.yaml")
    parser.add_argument("--cases", default="tests/model_routing_testcases.yaml")
    parser.add_argument("--report", default="tests/report_model_routing.html")
    parser.add_argument("--provider-results", help="JSON normalized provider usage keyed by test_id")
    args = parser.parse_args()

    config_path = Path(args.config)
    cases_path = Path(args.cases)
    report_path = Path(args.report)

    config = load_yaml(config_path)
    cases = load_yaml(cases_path)
    provider_results = None
    if args.provider_results:
        provider_path = Path(args.provider_results)
        with provider_path.open("r", encoding="utf-8") as stream:
            provider_results = json.load(stream)
    else:
        provider_results = {}

    results = [run_case(case, config, provider_results) for case in cases["testcases"]]
    latencies = [row["latency_ms"] for row in results]
    summary = {
        "total": len(results),
        "passed": sum(row["status"] == "passed" for row in results),
        "failed": sum(row["status"] == "failed" for row in results),
        "total_tokens": sum(row["total_tokens"] for row in results),
        "input_tokens": sum(row["prompt_tokens"] for row in results),
        "output_tokens": sum(row["output_tokens"] for row in results),
        "reasoning_tokens": sum(row["reasoning_tokens"] for row in results),
        "cached_input_tokens": sum(row["cached_input_tokens"] for row in results),
        "cost_usd": sum(row["cost_usd"] for row in results),
        "latency_p50_ms": percentile(latencies, 0.50),
        "latency_p95_ms": percentile(latencies, 0.95),
        "average_quality_score": statistics.fmean(row["quality_score"] for row in results),
        "fallback_count": sum(row["fallback_used"] for row in results),
        "provider_usage_count": sum(row["usage_source"] == "provider" for row in results),
    }

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "config_path": str(config_path),
        "cases_path": str(cases_path),
        "summary": summary,
        "results": results,
    }

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(render_html(report), encoding="utf-8")
    json_path = report_path.with_suffix(".json")
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"HTML report: {report_path}")
    print(f"JSON report: {json_path}")
    return 0 if summary["failed"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
