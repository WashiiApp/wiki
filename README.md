# Wiki do projeto Washii — Sistema de Agendamento para Lava-Jato e Estética Automotiva
Padrão LLM Wiki (Karpathy) + bundle OKF v0.2.

```
raw/        documentos originais (minimundo, requisitos, regras…) — imutáveis
wiki/       bundle OKF mantido pelo LLM (abra no Obsidian)
modelos/    modelos de página (fora do bundle)
tools/      esquema.base.md, gerar-esquemas.sh, lint.py
CLAUDE.md   instruções para Claude Code     (gerado)
GEMINI.md   instruções para Gemini CLI      (gerado)
```

## Uso
1. Copie um documento para `raw/` e peça: "Faça o ingest de raw/<arquivo>" (comece pelo minimundo; acompanhe o primeiro ingest de perto).
2. Responda às **Pendências** — elas são a principal saída do ingest.
3. Faça perguntas à wiki; peça "salve como Síntese" para respostas úteis.
4. Periodicamente: `pip install pyyaml && python tools/lint.py`, e peça "faça um lint da wiki".
5. Para mudar as regras do agente, edite **`tools/esquema.base.md`** e rode `./tools/gerar-esquemas.py` (mantém CLAUDE.md e GEMINI.md iguais).
6. `git init`: o histórico mostra o que o agente mudou e permite revisar.
