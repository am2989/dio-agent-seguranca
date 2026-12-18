from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
BASE = Path.cwd()

if not (BASE / "AGENTS.md").exists() or not (BASE / "agent" / "persona.md").exists():
    raise SystemExit(
        "Execute este script a partir da raiz do repositório DIO Agent "
        "(a pasta que contém AGENTS.md e agent/persona.md)."
    )

def append_once(path: Path, marker: str, content: str):
    current = path.read_text(encoding="utf-8")
    if marker not in current:
        path.write_text(current.rstrip() + "\n\n" + content.strip() + "\n", encoding="utf-8")

# Copia os artefactos do overlay para o repositório base.
for relative in [
    "skills/vulnerability-analysis/SKILL.md",
    "skills/vulnerability-analysis/README.md",
    "agent/knowledge/security-basics.md",
]:
    source = ROOT / relative
    destination = BASE / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)

agents_addition = (ROOT / "AGENTS-security-section.md").read_text(encoding="utf-8")
persona_addition = (ROOT / "agent/persona-security-section.md").read_text(encoding="utf-8")

append_once(BASE / "AGENTS.md", "skills/vulnerability-analysis/SKILL.md", agents_addition)
append_once(BASE / "agent/persona.md", "## Especialização em Cibersegurança", persona_addition)

print("Integração concluída. Confirme git diff e execute os testes do laboratório.")
