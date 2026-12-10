---
type: Regra de Negócio
codigo: RN-008
title: Acesso Público à Vitrine e Catálogo
description: Permite leitura pública de estabelecimentos, serviços ativos, disponibilidade, preços/durações, avaliações e tabelas de domínio, vedando acesso anônimo a dados pessoais ou transacionais.
tags: [regra-de-negocio, seguranca, acesso-publico, vitrine, anon]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:55:00-03:00 }
verified: []
sources:
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-categoria-servico-controller, resource: /fontes/contrato-categoria-servico-controller.md, title: Contrato de API - CategoriaServicoController }
  - { id: contrato-categoria-veiculo-controller, resource: /fontes/contrato-categoria-veiculo-controller.md, title: Contrato de API - CategoriaVeiculoController }
---

# Regra

Quando um usuário não autenticado ([Visitante](../atores/visitante.md), papel `anon`) ou autenticado consultar a vitrine pública da plataforma, então o sistema deve permitir exclusivamente operação de leitura (`SELECT`) sobre estabelecimentos ([Lava-jato](../entidades/lava-jato.md)), [Serviços](../entidades/servico.md) marcados como ativos (`ativo = true`), [Dias de Expediente](../entidades/dia-de-expediente.md) (`disponibilidade`), [Customizações de Serviço](../entidades/customizacao-servico.md) (`categoria_veiculo_servico`), [Avaliações](../entidades/avaliacao.md) e tabelas de domínio (`categoria_servico`, `categoria_veiculo`, `dias_semana`), bloqueando qualquer acesso de usuários não autenticados às tabelas de dados pessoais ou transacionais (`usuario`, `cliente`, `veiculo`, `agendamento`, `agendamento_servico`, `notificacao`, `telefone` e `usuario_telefone`).[^seguranca] (localização: Seção 2, subseção ANON e tabela RESUMO; Seção 3, módulos A, B e F)

# Exceções

* **Contradições e lacunas nos contratos REST:** Na configuração atual da API, rotas privadas de escrita em `LavaJatoController` e todas as rotas de `NotificacaoController` também ficaram públicas quando não há token Bearer ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)), enquanto as rotas `GET /lavajatos/{id}`, `GET /lavajatos/proximos`, `GET /lavajatos/{id}/expedientes`, `GET .../servicos`, `GET .../precos`, `GET .../avaliacoes`, `GET .../horarios-disponiveis`, `GET /categorias-servicos` e `GET /categorias-veiculos` confirmam o acesso público previsto nesta regra.[^contrato-lava-jato-controller] [^contrato-categoria-servico-controller] [^contrato-categoria-veiculo-controller]
* **Lacunas relacionadas:** Não está explícito se `lava_jato` deve ocultar estabelecimentos inativos (`ativo = false`) na leitura pública nem como o proprietário ou o histórico de agendamentos consultam serviços com `ativo = false` ([PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md), [PEN-007](../pendencias/pen-007-relacao-status-ativo-soft-delete.md)).

# Entidades afetadas

* [Lava-jato](../entidades/lava-jato.md) — leitura pública permitida para busca de estabelecimentos.
* [Serviço](../entidades/servico.md) — leitura pública restrita a registros ativos (`ativo = true`).
* [Dia de Expediente](../entidades/dia-de-expediente.md) — leitura pública de `disponibilidade` para consulta de horários.
* [Customização de Serviço](../entidades/customizacao-servico.md) — leitura pública de `categoria_veiculo_servico` para consulta de preços e durações.
* [Avaliação](../entidades/avaliacao.md) — leitura pública para reputação e vitrine dos estabelecimentos.

# Rastreabilidade

* Rege [RNF-002](../requisitos/rnf-002-seguranca-rls.md), [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md), [RF-020](../requisitos/rf-020-pesquisa-lava-jatos-localidade-proximidade.md), [RF-021](../requisitos/rf-021-pesquisa-servicos-categorias.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md).

[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-categoria-servico-controller]: [Contrato de API - CategoriaServicoController](../fontes/contrato-categoria-servico-controller.md)
[^contrato-categoria-veiculo-controller]: [Contrato de API - CategoriaVeiculoController](../fontes/contrato-categoria-veiculo-controller.md)
