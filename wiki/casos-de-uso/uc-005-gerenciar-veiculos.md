---
type: Caso de Uso
codigo: UC-005
codigo_original: UC05
title: Gerenciar Veículos
description: Permite que um Cliente cadastre, consulte, atualize, ative e desative veículos associados à sua conta no Washii.
tags: [caso-de-uso, veiculo, cliente]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-09T22:15:00-03:00 }
verified: []
sources:
  - { id: uc05, resource: /fontes/uc05-gerenciar-veiculos.md, title: Caso de Uso UC05 - Gerenciar Veículos }
---

# Ator

* Principal: [Cliente](../atores/cliente.md)
* Secundários: Nenhum ator externo adicional (a fonte lista "Sistema Washii" como ator secundário).[^uc05] (localização: Seção 2)

# Objetivo

Permitir que o [Cliente](../atores/cliente.md) gerencie os [Veículos](../entidades/veiculo.md) associados à sua conta — cadastrando, consultando, atualizando, ativando e desativando registros — mantendo a frota disponível para agendamentos e validando a titularidade e os campos obrigatórios.[^uc05] (localização: Seção 1 - Resumo)

# Pré-condições

* O cliente deve estar devidamente cadastrado e autenticado no sistema.
* Para realizar alterações, o veículo deve estar associado à conta do cliente.
* Para cadastrar um novo veículo, os dados obrigatórios devem ser informados pelo cliente.[^uc05] (localização: Seção 3)

# Fluxo principal

1. O cliente acessa a opção "Meus Veículos".
2. O sistema identifica a conta do cliente autenticado.
3. O sistema consulta os veículos associados à conta.
4. O sistema exibe a lista de veículos cadastrados, indicando seu status atual.
5. O cliente seleciona uma operação: cadastrar, visualizar, atualizar, ativar ou desativar veículo.
6. Para cadastrar um novo veículo, o cliente seleciona "Adicionar Veículo".
7. O sistema apresenta o formulário de cadastro.
8. O cliente informa os dados solicitados (a fonte exemplifica placa, modelo, cor e categoria, omitindo `marca` frente a [RF-007](../requisitos/rf-007-dados-veiculo.md), ver [PEN-014](../pendencias/pen-014-divergencias-campos-veiculo-servico-e-exclusao-fisica.md)).
9. O sistema valida os dados informados.
10. O sistema verifica se o veículo já está cadastrado ou associado de forma incompatível com a conta.
11. O sistema registra o novo veículo.
12. O sistema associa o veículo à conta do cliente.
13. O sistema define o veículo como `ativo`.
14. O sistema exibe uma mensagem informando que o veículo foi cadastrado com sucesso.[^uc05] (localização: Seção 5)

# Fluxos alternativos

* **FA01 (Atualizar dados do veículo):** Na lista de veículos, o cliente seleciona um veículo ativo ou inativo de sua conta, escolhe "Editar", altera os dados permitidos e confirma; o sistema valida, atualiza o cadastro e exibe confirmação.[^uc05] (localização: Seção 6, FA01)
* **FA02 (Desativar veículo):** O cliente seleciona um veículo ativo, escolhe "Desativar" e confirma; o sistema altera o status para `inativo`, impede uso em novos agendamentos e informa sucesso.[^uc05] (localização: Seção 6, FA02)
* **FA03 (Ativar veículo):** O cliente seleciona um veículo inativo e escolhe "Ativar"; o sistema verifica se os dados obrigatórios continuam válidos, altera o status para `ativo`, libera o veículo para novos agendamentos e exibe confirmação.[^uc05] (localização: Seção 6, FA03)
* **FA04 (Visualizar detalhes do veículo):** O cliente seleciona um veículo na lista e o sistema exibe os dados cadastrados e o status atual.[^uc05] (localização: Seção 6, FA04)

# Fluxos de exceção

* **EX01 (Dados obrigatórios não informados):** Se campos obrigatórios ficarem vazios no cadastro ou edição, o sistema impede a operação e destaca os campos pendentes.[^uc05] (localização: Seção 7, EX01)
* **EX02 (Placa já cadastrada):** Se já existir cadastro com a mesma placa, o sistema impede o cadastro e informa "Este veículo já está cadastrado no sistema."[^uc05] (localização: Seção 7, EX02; enriquece [PEN-005](../pendencias/pen-005-escala-avaliacao-obrigatoriedade-cadastros.md))
* **EX03 (Dados do veículo inválidos):** Se algum campo estiver em formato inválido, o sistema impede a conclusão e indica os dados a corrigir.[^uc05] (localização: Seção 7, EX03)
* **EX04 (Veículo não pertence à conta do cliente):** Se o cliente tentar acessar ou alterar veículo não associado à sua conta, o sistema impede a operação conforme [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md).[^uc05] (localização: Seção 7, EX04)
* **EX05 (Tentativa de desativar veículo utilizado em agendamento futuro):** Se existirem agendamentos futuros associados ao veículo, o sistema impede a desativação ou solicita ao cliente que trate os agendamentos vinculados conforme a regra de negócio ([RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md)).[^uc05] (localização: Seção 7, EX05)
* **EX06 (Veículo inativo selecionado para novo agendamento):** Se o cliente tentar iniciar agendamento com veículo `inativo`, o sistema impede o uso conforme [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md).[^uc05] (localização: Seção 7, EX06)
* **EX07 (Falha ao salvar os dados):** Em caso de erro de gravação, o sistema não confirma a operação, informa falha e mantém os dados anteriores intactos.[^uc05] (localização: Seção 7, EX07)

# Pós-condições

* Um novo veículo pode ser cadastrado e associado à conta do cliente, ou um veículo existente pode ser atualizado, ativado ou desativado.
* Veículos desativados deixam de ser disponibilizados para novos agendamentos.
* Os registros de veículos permanecem armazenados no sistema conforme as regras aplicáveis (alinhado a [RNF-005](../requisitos/rnf-005-soft-delete.md) e [RNF-006](../requisitos/rnf-006-controle-privilegios-grant-revoke.md)).[^uc05] (localização: Seção 4)

# Rastreabilidade

* Realiza [RF-006](../requisitos/rf-006-gerenciamento-veiculos-cliente.md) e [RF-007](../requisitos/rf-007-dados-veiculo.md).
* Aplica [RN-005](../regras-de-negocio/rn-005-validacao-veiculo-ativo.md) e [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md).
* Manipula as entidades [Veículo](../entidades/veiculo.md) e [Cliente](../entidades/cliente.md) (e consulta [Agendamento](../entidades/agendamento.md) em `EX05`).

[^uc05]: [Caso de Uso UC05 - Gerenciar Veículos](../fontes/uc05-gerenciar-veiculos.md)
