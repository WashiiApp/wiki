from pathlib import Path

base = Path("tools/esquema.base.md").read_text(encoding="utf-8")
for agente, arquivo, ferramenta in [
    ("claude", "CLAUDE.md", "Claude Code"),
    ("gemini", "GEMINI.md", "Antigravity"),
]:
    texto = (base.replace("{{AGENTE}}", agente)
                 .replace("{{ARQUIVO}}", arquivo)
                 .replace("{{FERRAMENTA}}", ferramenta))
    # grava bytes para forçar LF em qualquer sistema
    Path(arquivo).write_bytes(texto.encode("utf-8"))
    print("gerado", arquivo)