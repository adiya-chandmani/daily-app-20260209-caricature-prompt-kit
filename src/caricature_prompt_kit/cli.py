from __future__ import annotations

import json
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from .core import build_prompt, find_pii, mask_pii, to_prompt_card_md

app = typer.Typer(add_completion=False, help="Generate viral AI caricature prompts + privacy checks.")
console = Console()


@app.command()
def make(
    persona: str = typer.Option(..., help="Short description of you."),
    job: str = typer.Option(..., help="Your job title / role (avoid company names)."),
    vibes: str = typer.Option("", help="Quirks, hobbies, vibe words."),
    style: str = typer.Option("bold clean vector cartoon", help="Art style."),
    extras: str = typer.Option("", help="Optional extra notes."),
    out: Path | None = typer.Option(None, help="Write a markdown prompt card to this path."),
    json_out: Path | None = typer.Option(None, help="Write prompt + findings to JSON."),
    redact: bool = typer.Option(True, help="Auto-mask PII in provided fields."),
):
    """Generate a prompt; warn if you included PII."""

    combined = "\n".join([persona, job, vibes, style, extras])
    findings = find_pii(combined)

    if redact and findings:
        persona_r = mask_pii(persona, findings)
        job_r = mask_pii(job, findings)
        vibes_r = mask_pii(vibes, findings)
        style_r = mask_pii(style, findings)
        extras_r = mask_pii(extras, findings)
    else:
        persona_r, job_r, vibes_r, style_r, extras_r = persona, job, vibes, style, extras

    prompt = build_prompt(persona=persona_r, job=job_r, vibes=vibes_r, style=style_r, extras=extras_r)

    if findings:
        table = Table(title="Privacy check: potential PII detected")
        table.add_column("Kind", style="yellow")
        table.add_column("Match", style="red")
        table.add_column("Advice")
        for f in findings:
            table.add_row(f.kind, f.match, f.advice)
        console.print(table)
    else:
        console.print("No obvious PII detected.")

    console.print("\nPrompt:\n")
    console.print(prompt)

    if out:
        out.write_text(to_prompt_card_md(prompt), encoding="utf-8")
        console.print(f"\nWrote prompt card: {out}")

    if json_out:
        payload = {"prompt": prompt, "findings": [f.__dict__ for f in findings]}
        json_out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        console.print(f"Wrote JSON: {json_out}")


if __name__ == "__main__":
    app()
