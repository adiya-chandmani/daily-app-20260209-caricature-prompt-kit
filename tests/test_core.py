from caricature_prompt_kit.core import build_prompt, find_pii, mask_pii


def test_build_prompt_contains_fields():
    p = build_prompt(persona="developer", job="PM", vibes="coffee", style="vector")
    assert "developer" in p
    assert "PM" in p
    assert "coffee" in p
    assert "vector" in p


def test_find_and_mask_email():
    text = "contact me at test@example.com"
    findings = find_pii(text)
    assert any(f.kind == "email" for f in findings)
    masked = mask_pii(text, findings)
    assert "test@example.com" not in masked
    assert "[REDACTED]" in masked
