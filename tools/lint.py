#!/usr/bin/env python3
"""Lint do LLM Wiki: conformidade OKF v0.2 (ERRO) + regras do projeto (PROJ) + avisos (AVISO).
Uso: python tools/lint.py [pasta-do-bundle]   (padrão: wiki). Saída 1 se houver ERRO."""
import re, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("Instale PyYAML: pip install pyyaml")

root = Path(sys.argv[1] if len(sys.argv) > 1 else "wiki")
RESERVED = {"index.md", "log.md"}
# tipo -> (prefixo de código ou None, exige sources?)
TIPOS = {
    "Fonte": (None, False), "Ator": (None, True), "Entidade": (None, True),
    "Requisito Funcional": ("RF", True), "Requisito Não Funcional": ("RNF", True),
    "Regra de Negócio": ("RN", True), "Caso de Uso": ("UC", True),
    "Termo": (None, False), "Decisão": ("DEC", False), "Pendência": ("PEN", False),
    "Síntese": (None, False),
}
erros, proj, avisos = [], [], []
FM = re.compile(r"\A---\n(.*?)\n---\n?", re.S)
LINK = re.compile(r"\[[^\]]*\]\(([^)#\s]+)")
OFFSET = re.compile(r"(Z|[+-]\d\d:\d\d)$")
AGENTE = re.compile(r"^(claude|gemini|gpt|llm)", re.I)

files = sorted(root.rglob("*.md"))
ids = {str(f.relative_to(root).with_suffix("")) for f in files if f.name not in RESERVED}
inbound = dict.fromkeys(ids, 0)
codigos = defaultdict(list)
backlinks = defaultdict(set)
outlinks = defaultdict(set)
tipos_pag = {}

def check_ts(rel, label, v):
    ok = (v.tzinfo is not None) if isinstance(v, datetime) else bool(OFFSET.search(str(v)))
    if not ok: erros.append(f"{rel}: {label} sem offset UTC explícito")

for f in files:
    rel = str(f.relative_to(root)); cid = str(f.relative_to(root).with_suffix(""))
    txt = f.read_text(encoding="utf-8"); tipo = None
    if f.name == "log.md":
        for h in re.findall(r"^## (.+)$", txt, re.M):
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", h.strip()):
                erros.append(f"{rel}: título de data fora de YYYY-MM-DD: {h!r}")
    if f.name in RESERVED:
        if f.name == "index.md" and f.parent != root and txt.startswith("---"):
            erros.append(f"{rel}: index.md fora da raiz não deve ter frontmatter")
        body = txt
    else:
        m = FM.match(txt)
        if not m: erros.append(f"{rel}: sem frontmatter YAML"); continue
        try: fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e: erros.append(f"{rel}: frontmatter não parseável ({e})"); continue
        tipo = str(fm.get("type", "")).strip() if isinstance(fm, dict) else ""
        if not tipo: erros.append(f"{rel}: campo 'type' ausente ou vazio"); continue
        tipos_pag[cid] = tipo
        # modelo não preenchido
        if re.search(r"<[^<>\n]+>", m.group(1)):
            proj.append(f"{rel}: placeholder '<...>' no frontmatter (modelo não preenchido)")
        if re.search(r"-0+$", str(fm.get("codigo", "")).strip()):
            proj.append(f"{rel}: código placeholder ({fm.get('codigo')}); use o próximo número real")
        for k in ("title", "description"):
            if not fm.get(k): avisos.append(f"{rel}: campo recomendado '{k}' ausente")
        if isinstance(fm.get("generated"), dict) and "at" in fm["generated"]:
            check_ts(rel, "generated.at", fm["generated"]["at"])
        v = fm.get("verified") or []
        for e in ([v] if isinstance(v, dict) else v):
            if isinstance(e, dict):
                if "at" in e: check_ts(rel, "verified.at", e["at"])
                if AGENTE.match(str(e.get("by", ""))):
                    proj.append(f"{rel}: 'verified' preenchido por agente (deve ser human:<id>)")
        sa = fm.get("stale_after")
        if sa:
            check_ts(rel, "stale_after", sa)
            try:
                d = sa if isinstance(sa, datetime) else datetime.fromisoformat(str(sa).replace("Z", "+00:00"))
                if d.tzinfo and d <= datetime.now(timezone.utc): avisos.append(f"{rel}: conteúdo vencido (stale_after)")
            except ValueError: pass
        # ---- regras do projeto
        if tipo not in TIPOS:
            proj.append(f"{rel}: type '{tipo}' fora da lista do projeto")
        else:
            pref, exige_src = TIPOS[tipo]
            cod = str(fm.get("codigo", "")).strip()
            if pref:
                if not re.fullmatch(rf"{pref}-\d{{3,}}", cod): proj.append(f"{rel}: 'codigo' ausente/inválido (esperado {pref}-001)")
                else:
                    codigos[cod].append(rel)
                    if not f.name.startswith(cod.lower() + "-"): proj.append(f"{rel}: nome do arquivo deve começar com '{cod.lower()}-'")
            if tipo == "Fonte":
                ao = str(fm.get("arquivo_original", "")).strip()
                if not ao: proj.append(f"{rel}: Fonte sem 'arquivo_original' (ex.: raw/minimundo.md)")
                elif not (root.parent / ao).exists(): proj.append(f"{rel}: arquivo_original não existe: {ao}")
            if exige_src and not fm.get("sources"): proj.append(f"{rel}: sem 'sources' (rastreabilidade)")
            if fm.get("origem") not in (None, "explicita", "derivada"): proj.append(f"{rel}: 'origem' deve ser explicita|derivada")
            if tipo not in ("Fonte", "Síntese", "Termo") and not fm.get("origem"): avisos.append(f"{rel}: 'origem' não informada")
            for s in (fm.get("sources") or []):
                r = s.get("resource", "") if isinstance(s, dict) else ""
                if re.search(r"(^|/)raw/", r): proj.append(f"{rel}: sources.resource aponta para raw/; deve apontar para /fontes/<slug>.md")
                elif r.startswith("/") and not (root / r.lstrip("/")).exists():
                    proj.append(f"{rel}: source aponta para página inexistente: {r}")
            if tipo == "Pendência" and fm.get("status", "draft") == "draft":
                avisos.append(f"{rel}: pendência em aberto")
        body = txt[m.end():]
        if re.search(r"\[\^<[^<>\n]+>\]", body):
            proj.append(f"{rel}: rodapé com placeholder '<...>' (modelo não preenchido)")
        if "…" in body:
            avisos.append(f"{rel}: contém '…' (possível trecho de modelo não preenchido)")
    for tgt in LINK.findall(body):
        if re.match(r"[a-z]+://", tgt): continue
        if re.search(r"(^|/)raw/", tgt) and tipo != "Fonte":
            proj.append(f"{rel}: link direto para raw/ ({tgt}); cite a página Fonte"); continue
        if not tgt.endswith(".md"): continue
        if tgt.startswith("/"): proj.append(f"{rel}: link com caminho '/' no corpo ({tgt}); use caminho relativo (../ ou ./)")
        p = (root / tgt.lstrip("/")) if tgt.startswith("/") else (f.parent / tgt)
        try: t = str(p.resolve().relative_to(root.resolve()).with_suffix(""))
        except ValueError: continue
        if t in inbound: inbound[t] += 1; backlinks[t].add(cid); outlinks[cid].add(t)
        if not p.exists() and p.name not in RESERVED: avisos.append(f"{rel}: link para página inexistente: {tgt}")

for c, fs in codigos.items():
    if len(fs) > 1: proj.append(f"código duplicado {c}: {', '.join(fs)}")
for i, n in inbound.items():
    if n == 0 and tipos_pag.get(i) not in ("Fonte",): avisos.append(f"{i}: página órfã")
# rastreabilidade mínima
for i, t in tipos_pag.items():
    ref = {tipos_pag.get(b) for b in backlinks[i]} | {tipos_pag.get(o) for o in outlinks[i]}
    if t.startswith("Requisito") and not ({"Regra de Negócio", "Caso de Uso"} & ref):
        avisos.append(f"{i}: requisito sem regra de negócio ou caso de uso ligado")
    if t == "Entidade" and not re.search(r"^# Atributos", (root / f"{i}.md").read_text(encoding="utf-8"), re.M):
        avisos.append(f"{i}: entidade sem seção '# Atributos'")

for e in erros: print("ERRO  ", e)
for p in proj: print("PROJ  ", p)
for a in avisos: print("AVISO ", a)
print(f"\n{len(ids)} conceitos | {len(erros)} erros OKF | {len(proj)} regras do projeto | {len(avisos)} avisos")
sys.exit(1 if erros else 0)