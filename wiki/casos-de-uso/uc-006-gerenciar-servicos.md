---
type: Caso de Uso
codigo: UC-006
codigo_original: UC06
title: Gerenciar Serviços
description: Permite que o Lava-jato cadastre, edite, configure preços e durações por categoria de veículo e ative ou desative serviços em seu catálogo.
tags: [caso-de-uso, servico, lava-jato, catalogo]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc06, resource: /fontes/uc06-gerenciar-servicos.md, title: Caso de Uso UC06 - Gerenciar Serviços }
---

# Ator

* Principal: [Lava-jato](../atores/lava-jato.md)
* Secundários: Nenhum.[^uc06] (localização: Seção 2)

# Objetivo

Permitir que o [Lava-jato](../atores/lava-jato.md) cadastre, edite, ative ou desative e configure os [Serviços](../entidades/servico.md) de seu catálogo, definindo preço e duração específicos por [categoria de veículo](../glossario/categoria-de-veiculo.md) atendida ([Customização de Serviço](../entidades/customizacao-servico.md)).[^uc06] (localização: Seção 1 - Resumo)

# Pré-condições

* O lava-jato deve estar devidamente cadastrado e autenticado no sistema.
* Deve existir ao menos uma [Categoria de serviço](../glossario/categoria-de-servico.md) e uma [Categoria de veículo](../glossario/categoria-de-veiculo.md) cadastradas no sistema (dados de domínio pré-existentes).[^uc06] (localização: Seção 3)

# Fluxo principal

1. O lava-jato acessa a área de gerenciamento de catálogo de serviços.
2. O sistema exibe a lista de serviços já cadastrados e a opção "Adicionar Novo Serviço".
3. O lava-jato seleciona "Adicionar Novo Serviço".
4. O sistema exibe o formulário solicitando nome, descrição e categoria de serviço (dentre as categorias pré-cadastradas).
5. O lava-jato preenche nome, descrição e seleciona a categoria de serviço.
6. O sistema exibe as categorias de veículo disponíveis para seleção.
7. Para cada categoria de veículo selecionada, o lava-jato informa o preço e a duração do serviço conforme [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md).
8. O lava-jato confirma o cadastro.
9. O sistema valida os campos obrigatórios e verifica se ao menos uma categoria de veículo foi configurada ([RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md)).
10. O sistema salva o serviço com status `ativo` por padrão.
11. O sistema exibe mensagem de confirmação e retorna à lista de serviços atualizada.[^uc06] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Editar serviço existente):** O lava-jato seleciona um serviço cadastrado, altera os campos desejados (incluindo preços/durações por categoria) e confirma; o sistema valida, salva e retorna ao passo 11. Alterações de preço não afetam agendamentos já realizados, que mantêm o valor congelado no momento da contratação ([RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md)).[^uc06] (localização: Seção 6, FA01)
* **FA02 (Adicionar ou remover categoria de veículo atendida):** Em um serviço cadastrado, o lava-jato adiciona nova categoria com preço e duração ou remove categoria previamente configurada (passando a não atender aquele porte), retornando ao passo 11.[^uc06] (localização: Seção 6, FA02)
* **FA03 (Ativar ou desativar serviço):** O lava-jato ativa ou desativa um serviço existente. Serviços desativados deixam de aparecer imediatamente na pesquisa pública (`UC08`, ainda não ingerido), mas permanecem visíveis para o próprio lava-jato na área de gerenciamento e nos agendamentos já vinculados (ver [PEN-012](../pendencias/pen-012-granularidade-rls-perfis-e-visibilidade-inativos.md)).[^uc06] (localização: Seção 6, FA03)

# Fluxos de exceção

* **EX01 (Campo obrigatório não preenchido):** No passo 9, se nome ou categoria de serviço não forem preenchidos, o sistema impede o salvamento e indica os campos pendentes (sobre a obrigatoriedade de `descrição`, ver [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)).[^uc06] (localização: Seção 7, EX01)
* **EX02 (Nenhuma categoria de veículo configurada):** No passo 9, se nenhuma categoria de veículo tiver preço/duração configurados, o sistema impede o salvamento conforme [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md) e [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md).[^uc06] (localização: Seção 7, EX02)
* **EX03 (Nome de serviço duplicado no mesmo lava-jato):** No passo 9, se já existir serviço com o mesmo nome cadastrado pelo mesmo lava-jato, o sistema impede o salvamento conforme [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md).[^uc06] (localização: Seção 7, EX03)
* **EX04 (Tentativa de excluir serviço com agendamentos vinculados):** Se o lava-jato tentar excluir permanentemente um serviço com agendamentos ainda não concluídos ou não cancelados, o sistema impede a exclusão física e orienta desativá-lo (`FA03`). **Contradição registrada:** `RNF-005` e `seguranca.md` (`RNF-006`) vedam `DELETE` em `servico` de forma geral; aberto em [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md).[^uc06] (localização: Seção 7, EX04)

# Pós-condições

* O serviço é criado ou atualizado no catálogo do lava-jato com seus preços e durações associados por categoria de veículo.
* Serviços marcados como inativos deixam de aparecer na pesquisa pública (`UC08`), mas permanecem visíveis nos agendamentos já vinculados e para o próprio lava-jato.[^uc06] (localização: Seção 4 e Seção 6, FA03)

# Rastreabilidade

* Realiza [RF-008](../requisitos/rf-008-gerenciamento-servicos-lava-jato.md) e [RF-009](../requisitos/rf-009-customizacao-preco-duracao-servico.md).
* Aplica [RN-002](../regras-de-negocio/rn-002-customizacao-servicos-por-veiculo.md), [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md), [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) e [RN-012](../regras-de-negocio/rn-012-unicidade-nome-servico-e-congelamento-preco.md).
* Manipula as entidades [Serviço](../entidades/servico.md), [Customização de Serviço](../entidades/customizacao-servico.md) e [Lava-jato](../entidades/lava-jato.md).

[^uc06]: [Caso de Uso UC06 - Gerenciar Serviços](../fontes/uc06-gerenciar-servicos.md)
