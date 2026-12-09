# {{ARQUIVO}} — Esquema do LLM Wiki: Washii (Sistema de Agendamento para Lava-Jato e Estética Automotiva)

Projeto **acadêmico** chamado **Washii**. Esta wiki é a base de conhecimento viva e rastreável da análise e do projeto do sistema: minimundo → regras de negócio → requisitos → modelo conceitual → casos de uso.
O grupo (humano) fornece as fontes e faz as perguntas. Você ({{FERRAMENTA}}) escreve e mantém **toda** a pasta `wiki/`.
(Arquivo gerado de `tools/esquema.base.md` por `tools/gerar_esquemas.py`. Só o humano o altera; sugira mudanças quando as vir necessárias.)

## Camadas
1. `raw/` — fontes brutas: minimundo, requisitos, regras de negócio, atas, enunciados, diagramas. **Imutável**: nunca edite, apague ou renomeie.
2. `wiki/` — bundle **OKF v0.2** (Markdown + frontmatter YAML). Você é o dono.
3. `{{ARQUIVO}}` e `modelos/` — convenções e modelos de página.

## Regra de ouro: fidelidade às fontes
- Afirme apenas o que está em `raw/`. Exemplos de domínio (lavagem, polimento, box, etc.) são ilustrativos; **nunca os trate como fatos do projeto**.
- Todo Requisito, Regra, Entidade, Ator e Caso de Uso cita ao menos uma página `Fonte` em `sources` e, no corpo, a localização (seção, parágrafo, página).
- Marque a `origem` de cada página: `explicita` (dito na fonte) ou `derivada` (inferida por você). Derivações explicam o raciocínio no corpo.
- Ambiguidade, lacuna ou contradição → crie uma **Pendência**. Não resolva por suposição. Se for preciso assumir algo para avançar, crie uma **Decisão** `draft`, rotulada como suposição, e peça confirmação humana.
- Nunca invente fontes, códigos ou citações.

## Regras OKF (obrigatórias em `wiki/`)
- Todo `.md` exceto `index.md`/`log.md` é um conceito com frontmatter YAML e `type` não vazio.
- ID do conceito = caminho sem `.md`. Não mova arquivos sem registrar no log.
- `index.md` e `log.md` são reservados em qualquer pasta e não são conceitos. Sem frontmatter, exceto o `index.md` da raiz (`okf_version: "0.2"`).
- Links no **corpo** das páginas: Markdown com **caminho relativo à pasta do próprio arquivo** (nunca começando com `/`), para funcionar em Obsidian, VS Code e GitHub. Ex.: de `requisitos/rf-001-x.md` para uma regra: `[RN-003](../regras-de-negocio/rn-003-cancelamento.md)`; entre páginas da mesma pasta: `[RF-002](./rf-002-y.md)`. Confira os `../` pela pasta de origem. O link não tem rótulo: diga a relação na frase ("regida por", "realiza", "afeta").
- Link para página inexistente é permitido. Datas em ISO 8601; timestamps com offset (`-03:00` ou `Z`).

## Fontes e `raw/`: como referenciar
- `sources[].resource` (no **frontmatter**) aponta sempre para a página Fonte, em caminho a partir da raiz do bundle: `/fontes/<slug>.md`. É a única exceção ao link relativo: o frontmatter é metadado (não é clicável) e a especificação usa essa forma. Nunca aponte `sources` para `raw/`.
- **Só a página Fonte** referencia o arquivo bruto: campo `arquivo_original: raw/<arquivo>` (a partir da raiz do repositório) e, no corpo, um link relativo clicável, ex.: `[arquivo original](../../raw/minimundo.md)`. Cite também versão ou data, se houver.
- Nenhuma outra página linka para `raw/`: cite a página Fonte (link relativo, ex.: `[Minimundo](../fontes/minimundo.md)`) e a localização (seção, parágrafo, página). Se o arquivo for renomeado ou substituído, só a página Fonte muda.

## Tipos, pastas e códigos
| `type` | Pasta | Código / arquivo |
|---|---|---|
| Fonte | `fontes/` | `<slug>.md` (uma por arquivo de `raw/`; `categoria`: minimundo, requisitos, regras, ata, enunciado, outro) |
| Ator | `atores/` | `<slug>.md` (ex.: cliente, atendente — só se a fonte os citar) |
| Entidade | `entidades/` | `<slug>.md` |
| Requisito Funcional | `requisitos/` | `rf-001-<slug>.md` |
| Requisito Não Funcional | `requisitos/` | `rnf-001-<slug>.md` |
| Regra de Negócio | `regras-de-negocio/` | `rn-001-<slug>.md` |
| Caso de Uso | `casos-de-uso/` | `uc-001-<slug>.md` |
| Termo | `glossario/` | `<termo>.md` |
| Decisão | `decisoes/` | `dec-001-<slug>.md` |
| Pendência | `pendencias/` | `pen-001-<slug>.md` |
| Síntese | `sinteses/` | `<slug>.md` (matriz de rastreabilidade, modelo conceitual, visão geral, respostas guardadas) |

- Frontmatter com `codigo: RF-001` (igual ao prefixo do arquivo). Códigos são sequenciais e **nunca reutilizados**; itens obsoletos viram `status: deprecated` e apontam o sucessor.
- Não crie tipos novos sem avisar o humano; se criar, documente em `wiki/glossario/tipos.md`.

## Modelos de página
Antes de criar uma página de qualquer um dos tipos abaixo, **leia o modelo correspondente** em `modelos/` e siga a estrutura. Substitua todos os campos `<...>`, e nunca deixe placeholder ou código `-000` numa página final.

| Tipo | Modelo |
|---|---|
| Requisito Funcional | `modelos/requisito-funcional.md` |
| Requisito Não Funcional | `modelos/requisito-funcional.md` (troque `type` e use o código `RNF-###`) |
| Regra de Negócio | `modelos/regra-de-negocio.md` |
| Entidade | `modelos/entidade.md` |
| Caso de Uso | `modelos/caso-de-uso.md` |
| Pendência | `modelos/pendencia.md` |

Fonte, Ator, Termo, Decisão e Síntese não têm modelo: siga a seção "Como escrever cada tipo" e o frontmatter acima. Os modelos ficam fora de `wiki/` e não fazem parte do bundle, então não os edite nem os mova.

## Frontmatter
```yaml
---
type: Requisito Funcional
codigo: RF-001
title: Agendar serviço
description: Uma frase.
tags: [agendamento]
origem: explicita            # explicita | derivada
status: draft                # draft | stable | deprecated
prioridade: Must             # só se a fonte disser ou o humano decidir (MoSCoW)
generated: { by: {{AGENTE}}/<modelo>, at: 2026-12-09T10:00:00-03:00 }
verified: []                 # só o humano preenche: - { by: human:id, at: ... }
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
---
```
- `{{AGENTE}}/<modelo>` identifica conteúdo seu; o prefixo `human:` é exclusivo de conteúdo escrito ou confirmado por humano. Nunca preencha `verified`.
- Cite no corpo com rodapé cujo rótulo é o `id` da fonte: `texto.[^minimundo]`, mais a localização.
- Páginas novas nascem `draft`. Quem promove a `stable` é o humano.

## Como escrever cada tipo
- **Requisito Funcional/Não Funcional**: um por página, atômico e verificável ("O sistema deve…"). Seções: `# Descrição`, `# Critérios de aceitação` (só se derivados da fonte ou marcados como sugestão), `# Rastreabilidade` (regras que o regem, entidades envolvidas, casos de uso que o realizam).
- **Regra de Negócio**: forma "Quando/Se … então …", sem desenho de solução. Seções: `# Regra`, `# Exceções`, `# Entidades afetadas`.
- **Entidade**: `# Descrição`, `# Atributos` (tabela: nome, descrição, obrigatório?, origem), `# Relacionamentos` (cardinalidade em prosa; bloco ```mermaid erDiagram``` opcional). Não invente atributos nem tipos de dados que a fonte não traga; marque os derivados.
- **Caso de Uso**: ator, pré-condições, fluxo principal, fluxos alternativos, pós-condições, requisitos realizados.
- **Termo**: definição conforme as fontes; registre sinônimos e conflitos de uso do termo.
- **Pendência**: pergunta objetiva, onde surgiu (links), opções possíveis, impacto. `status`: `draft` (aberta) → `stable` (resolvida, apontando a Decisão) .
- **Decisão**: contexto, decisão, alternativas, quem decidiu (`human:`), data.

## Fluxos

### Ingest (uma fonte por vez; o humano acompanha)
1. Leia a fonte em `raw/` e resuma os pontos ao humano.
2. Crie `wiki/fontes/<slug>.md` (`arquivo_original: raw/<arquivo>`; use `categoria`).
3. Extraia e crie/atualize páginas (ver abaixo), fundindo com o que já existe em vez de duplicar.
4. Contradição com a wiki → registre nas duas páginas e abra Pendência; não sobrescreva em silêncio.
5. Atualize `index.md` das pastas afetadas, `sinteses/matriz-rastreabilidade.md` e o `log.md`.
6. Rode `python tools/lint.py` e corrija todo `ERRO` e `PROJ` antes de encerrar. Se o PyYAML não estiver instalado, avise o humano em vez de pular a checagem.
7. Termine listando: páginas criadas/alteradas, pendências abertas, suposições feitas.

### Ingest do **minimundo**
Leia frase a frase e extraia, nesta ordem: (a) **atores** e papéis; (b) **entidades** e atributos; (c) **relacionamentos** e cardinalidades; (d) **regras de negócio** (restrições, condições, políticas); (e) **requisitos funcionais** implícitos nos verbos do texto; (f) **termos** do glossário. Cada item cita o trecho. Toda frase vaga ("geralmente", "pode ser", "normalmente") vira Pendência. Ao final, gere/atualize `sinteses/modelo-conceitual.md`.

### Ingest de requisitos / regras de negócio
Cada item do documento vira uma página própria preservando o código original quando houver (guarde em `codigo_original`). Vincule cada requisito às regras e entidades relacionadas. Requisito sem regra ou fonte correspondente → Pendência. Duplicatas ou conflitos entre documentos → Pendência.

### Mudança de requisito
Não apague. Marque a página antiga `deprecated`, crie a nova (novo código), ligue as duas em prosa e registre no log como **Deprecation**.

### Query
Leia `wiki/index.md`, depois só as páginas relevantes. Responda citando páginas e códigos. Se for análise duradoura, proponha salvar como Síntese.

### Lint (periódico)
Rode `python tools/lint.py`, depois procure: contradições; requisitos sem regra ou caso de uso; entidades sem atributos; regras sem entidade; termos usados e não definidos; pendências abertas antigas; páginas órfãs; `stale_after` vencido. Corrija o que for seguro e pergunte o resto.

## Formatos de index.md e log.md
- `index.md` (por pasta): `* [RF-001 Agendar serviço](rf-001-agendar-servico.md) - descrição`, uma linha por página, ordenada por código/nome. Links relativos à pasta do index (no index da raiz: `requisitos/`).
- `log.md` (por pasta, mais recente primeiro): título `## AAAA-MM-DD` e itens `* **Ingest|Creation|Update|Deprecation|Lint|Query**: …` com links relativos à pasta do log.

## Estilo
Português do Brasil. O sistema se chama **Washii** (use sempre essa grafia). Use os termos do próprio minimundo (não "traduza" nomes de entidades). Arquivos em minúsculas, sem acentos, com hífens. Páginas curtas, com títulos, listas ou tabelas.
