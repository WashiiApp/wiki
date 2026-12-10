---
type: Pendência
codigo: PEN-017
title: Incompatibilidade de chaves INT vs UUID e erros de modelagem no Modelo Lógico
description: O modelo lógico em BRMW tipa todas as PKs/FKs como INT (em conflito com auth.uid() UUID), usa coordenadas INT, preco FLOAT, duracao TIME e traz erros de digitação e tipagem.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:45:00-03:00 }
verified: []
sources:
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-cliente-controller, resource: /fontes/contrato-cliente-controller.md, title: Contrato de API - ClienteController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-notificacao-controller, resource: /fontes/contrato-notificacao-controller.md, title: Contrato de API - NotificacaoController }
  - { id: contrato-categoria-servico-controller, resource: /fontes/contrato-categoria-servico-controller.md, title: Contrato de API - CategoriaServicoController }
  - { id: contrato-categoria-veiculo-controller, resource: /fontes/contrato-categoria-veiculo-controller.md, title: Contrato de API - CategoriaVeiculoController }
---

# Pergunta

1. As chaves primárias e estrangeiras de [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md) (e as respectivas FKs nas demais tabelas) devem ser corrigidas no Modelo Lógico de `INT` para `UUID` para compatibilidade com `auth.uid()` do Supabase Auth ([RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md))?
2. Os erros evidentes de tipagem e nomenclatura no Modelo Lógico devem ser corrigidos para o DDL final em [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md):
   * `notificacao.titulo` tipado como `INT` → corrigir para `VARCHAR`?
   * Tabela `avalicao` e colunas `idCLIENTE` / `idSERVICO` → padronizar para `avaliacao`, `id_cliente` e `id_servico` (conforme `seguranca.md`)?
   * Tabela `dias_semanas` (plural no lógico) → padronizar para `dias_semana` (conforme modelo conceitual e `seguranca.md`)?
   * `usuario_telefone` marcando `id`, `id_usuario` e `id_telefone` simultaneamente como `PK` → definir se a PK será apenas `id` (com `UNIQUE(id_usuario, id_telefone)`) ou chave composta `(id_usuario, id_telefone)`?
3. Em [Lava-jato](../entidades/lava-jato.md), a coluna `coordenadas` tipada como um único `INT` será substituída por `latitude` e `longitude` decimais (`NUMERIC`/`DOUBLE PRECISION`) ou tipo geográfico (`POINT`/`GEOGRAPHY`) para atender [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md) e [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)?
4. Os valores monetários (`preco`, `preco_total`) em `FLOAT` e durações (`duracao`, `duracao_total`) em `TIME` devem ser ajustados para `NUMERIC(10,2)` e `INTEGER` (minutos) ou `INTERVAL`?

# Onde surgiu

* [Diagramas MER](../fontes/diagrama-mer.md) (Modelo Lógico BRMW) — apresenta todas as PKs/FKs como `INT`, `notificacao.titulo INT`, tabela `avalicao` (`idCLIENTE`, `idSERVICO`), `dias_semanas`, `usuario_telefone` com três colunas `PK`, `lava_jato.coordenadas INT`, `preco`/`preco_total FLOAT` e `duracao`/`duracao_total TIME`.
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 3) — exige `auth.uid()` (`UUID` do Supabase Auth) para `usuario.id`, `cliente.id`, `lava_jato.id` e `veiculo.id_cliente`, além de citar `avaliacao` e `dias_semana`.
* [RF-003](../requisitos/rf-003-cadastro-dados-lava-jato.md) e [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md) — exigem coordenadas geográficas (latitude/longitude) para mapas e rotas.
* **Evidência nos contratos REST (`AuthController`, `ClienteController`, `AgendamentoController`, `LavaJatoController`, `NotificacaoController`, `CategoriaServicoController`, `CategoriaVeiculoController`):** Todos os 7 contratos confirmam `UUID` para todas as chaves primárias e estrangeiras, `latitude`/`longitude` decimais para coordenadas, `titulo` textual em `NotificacaoResponse`, `preco`/`precoTotal` decimais e `duracao`/`duracaoTotal` no formato `TIME` (`"HH:mm:ss"`), além de `duracaoTotalMinutos` inteiro em `/horarios-disponiveis` — reforçando a Opção 1 de correção do Modelo Lógico BRMW.

# Opções

1. Atualizar o Modelo Lógico BRMW e o DDL PostgreSQL corrigindo `id` de usuários/perfis para `UUID`, `notificacao.titulo` para `VARCHAR`, renomeando `avalicao`/`dias_semanas` para `avaliacao`/`dias_semana`, convertendo `coordenadas` em `latitude`/`longitude` (`NUMERIC`), ajustando `preco` para `NUMERIC` e `duracao` para `INTEGER`/`INTERVAL`, e corrigindo a PK de `usuario_telefone`.
2. Manter `id` inteiro nas tabelas de negócio e adicionar coluna separada `auth_user_id UUID` em `usuario`, aplicando apenas as correções tipográficas (`titulo`, `avalicao`, `coordenadas`).

# Impacto

Sem a resolução dessas inconsistências, o esquema lógico não pode ser implementado diretamente no PostgreSQL com Supabase Auth ([RNF-002](../requisitos/rnf-002-seguranca-rls.md), [RNF-003](../requisitos/rnf-003-banco-postgresql.md), [RNF-007](../requisitos/rnf-007-autenticacao-supabase-auth.md)), inviabiliza o armazenamento de títulos textuais de notificação e de coordenadas geográficas ([RF-019](../requisitos/rf-019-geracao-notificacoes-agendamento.md), [RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md)) e entra em desacordo com os nomes de tabelas usados nas políticas de segurança.
