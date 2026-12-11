---
type: Entidade
title: Lava-jato
description: Especialização de Usuário que representa o estabelecimento prestador de serviços com capacidade simultânea, endereço completo e expediente.
tags: [entidade, lava-jato, estabelecimento]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T21:20:00-03:00 }
verified: []
sources:
  - { id: minimundo, resource: /fontes/minimundo.md, title: Minimundo }
  - { id: requisitos, resource: /fontes/requisitos.md, title: Requisitos }
  - { id: regras-de-negocio, resource: /fontes/regras-de-negocio.md, title: Regras de Negócio }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: diagrama-mer, resource: /fontes/diagrama-mer.md, title: Diagramas MER (Modelo Conceitual e Lógico) }
  - { id: contrato-auth-controller, resource: /fontes/contrato-auth-controller.md, title: Contrato de API - AuthController }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
  - { id: contrato-agendamento-controller, resource: /fontes/contrato-agendamento-controller.md, title: Contrato de API - AgendamentoController }
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Descrição

Especialização de [Usuário](./usuario.md) que representa o estabelecimento prestador de serviços de lava-jato no sistema Washii.[^minimundo] (localização: parágrafos 2 e 3)

No banco PostgreSQL (tabela `lava_jato`), a leitura (`SELECT`) é pública (`anon` e `authenticated`, [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)) para busca de estabelecimentos na plataforma, enquanto `INSERT` e `UPDATE` são restritos exclusivamente ao dono do estabelecimento (`id = auth.uid()`, [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).[^seguranca] (localização: Seção 2, tabela RESUMO; Seção 3.A) A eventual filtragem de estabelecimentos inativos na vitrine está registrada em [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md). Nos diagramas MER, `id` aparece como `PK, FK INT` (divergindo de `UUID`/`auth.uid()`), `coordenadas` figura como um único `INT` em vez de `latitude`/`longitude` ([PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)) e `cep` consta apenas no modelo lógico ([PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^diagrama-mer] (localização: Modelo Conceitual e Modelo Lógico)

Nos contratos REST (`AuthController` e `LavaJatoController`), confirmam-se `id` como `UUID`, `cep` obrigatório no cadastro e atualização, `fluxoSimultaneo`, `latitude` e `longitude` decimais (`coordenadas` no registro e campos planos no `PUT`), além do campo textual único `telefone` em `AtualizacaoLavaJatoRequest` ([PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md)).[^contrato-auth-controller] [^contrato-lava-jato-controller] (localização: `AuthController` `POST /auth/register/lava-jato`; `LavaJatoController` seção Cadastro e busca) A API também expõe `DELETE /lavajatos/{id}` e `AgendamentoRequest` exige `lavaJatoId` diretamente ([PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^contrato-lava-jato-controller] [^contrato-agendamento-controller] Contudo, as rotas de `LavaJatoController` permanecem configuradas como públicas ([PEN-022](../pendencias/pen-022-seguranca-rotas-publicas-avaliacao-sem-token-erros-http.md)). Na camada de mídia ([RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md)), a foto de perfil do lava-jato é classificada como **alta leitura / baixa escrita**, armazenada em `lavajatos/{id}/perfil.{ext}` no bucket `fotos-perfil`, e sua atualização invalida o cache Redis (`lavaJatoCache.invalidarCache(id)`, [RNF-008](../requisitos/rnf-008-camada-cache-aside-redis-caffeine.md)).[^object-store] (localização: Alta leitura / Baixa escrita e LavaJatoService/LavaJatoController)

# Atributos

| Nome | Descrição | Obrigatório? | Origem |
|---|---|---|---|
| id | Identificador herdado de [Usuário](./usuario.md) (`PK, FK INT` no modelo lógico; `UUID`/`auth.uid()` em segurança; ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md)).[^diagrama-mer] [^seguranca] | Sim | explicita |
| CNPJ | Cadastro Nacional da Pessoa Jurídica (`cnpj VARCHAR` no modelo lógico), validado matematicamente e único no sistema ([RN-006](../regras-de-negocio/rn-006-unicidade-validacao-estabelecimento.md)). | Sim | explicita |
| razão social | Nome empresarial oficial registrado do estabelecimento (`razao_social VARCHAR` no modelo lógico). | Sim | explicita |
| nome fantasia | Nome comercial pelo qual o estabelecimento é conhecido (`nome_fantasia VARCHAR` no modelo lógico). | Sim | explicita |
| capacidade de atendimento simultâneo | Limite máximo de atendimentos simultâneos suportados pelo estabelecimento (`fluxo_simultaneo INT` nos diagramas MER; [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md)).[^diagrama-mer] | Sim | explicita |
| logradouro | Rua, avenida ou logradouro do endereço completo (`logradouro VARCHAR` no modelo lógico). | Sim | explicita |
| número | Número do imóvel no logradouro (`numero VARCHAR` no modelo lógico). | Sim | explicita |
| bairro | Bairro do endereço completo (`bairro VARCHAR` no modelo lógico). | Sim | explicita |
| CEP | Código de Endereçamento Postal do estabelecimento (`cep VARCHAR` no modelo lógico; ausente no modelo conceitual, ver [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)). | Sim | explicita |
| latitude / longitude (coordenadas) | Coordenadas geográficas decimais para localização e rotas ([RF-023](../requisitos/rf-023-integracao-mapas-geolocalizacao.md) e `GET /lavajatos/proximos`), confirmadas nos contratos REST (`latitude` entre -90 e 90, `longitude` entre -180 e 180); nos diagramas MER constam como atributo singular `coordenada` e `coordenadas INT` — ver [PEN-017](../pendencias/pen-017-tipos-chaves-int-uuid-e-erros-modelo-logico.md).[^diagrama-mer] [^contrato-auth-controller] [^contrato-lava-jato-controller] | Sim | explicita |

# Relacionamentos

* Um(a) Lava-jato é uma especialização total e disjunta de [Usuário](./usuario.md) (cardinalidade: 1 para 1).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 2; Modelo Conceitual BRMW)
* Um(a) Lava-jato possui [Dia de Expediente](./dia-de-expediente.md) (`disponibilidade`) (cardinalidade: `1` para `1..N` no minimundo e no modelo conceitual `opera`; `1` para `0..N` no modelo lógico — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 3; Modelo Conceitual e Lógico BRMW)
* Um(a) Lava-jato oferece [Serviço](./servico.md) (cardinalidade: `1` para `1..N` no minimundo; `1` para `0..N` nos modelos conceitual `oferece` e lógico — ver [PEN-019](../pendencias/pen-019-divergencias-cardinalidade-conceitual-logico.md)).[^minimundo] [^diagrama-mer] (localização: minimundo parágrafo 5; Modelo Conceitual e Lógico BRMW)
* Um(a) Lava-jato atende [Agendamento](./agendamento.md) (cardinalidade derivada `1` para `0..N` via [RN-001](../regras-de-negocio/rn-001-validacao-capacidade-simultanea.md) e [RF-025](../requisitos/rf-025-exibicao-horarios-disponiveis.md), confirmada no contrato `POST /agendamentos` que exige `lavaJatoId` diretamente; nos diagramas MER essa ligação não existe diretamente e ocorre apenas por meio dos serviços em `agendamento_servico` — ver [PEN-018](../pendencias/pen-018-novos-campos-e-lacunas-estruturais-mer.md)).[^regras-de-negocio] [^requisitos] [^diagrama-mer] [^contrato-agendamento-controller] (localização: RN01; tabela RF, linha RF25; Modelo Conceitual e Lógico BRMW; `AgendamentoController` `POST /agendamentos`)

[^minimundo]: [Minimundo do sistema Washii](../fontes/minimundo.md)
[^requisitos]: [Requisitos do sistema Washii](../fontes/requisitos.md)
[^regras-de-negocio]: [Regras de Negócio do sistema Washii](../fontes/regras-de-negocio.md)
[^seguranca]: [Segurança e Controle de Acesso do sistema Washii](../fontes/seguranca.md)
[^diagrama-mer]: [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](../fontes/diagrama-mer.md)
[^contrato-auth-controller]: [Contrato de API - AuthController](../fontes/contrato-auth-controller.md)
[^contrato-lava-jato-controller]: [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md)
[^contrato-agendamento-controller]: [Contrato de API - AgendamentoController](../fontes/contrato-agendamento-controller.md)
[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
