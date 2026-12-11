# Log de entidades

## 2026-12-11
* **Ingest**: Atualizadas [Agendamento](agendamento.md) (`versao` / `@Version` e limitação na criação concorrente), [Usuário](usuario.md) (`fotoPerfil` como URL pública `String`), [Cliente](cliente.md) e [Lava-jato](lava-jato.md) (chaves no bucket `fotos-perfil` e invalidação do cache Redis) a partir de `acid_cap.md` e `object_store.md`.

## 2026-12-10
* **Ingest**: Atualizadas as 14 entidades ([Usuário](usuario.md), [Cliente](cliente.md), [Lava-jato](lava-jato.md), [Telefone](telefone.md), [Veículo](veiculo.md), [Categoria de Veículo](categoria-veiculo.md), [Categoria de Serviço](categoria-servico.md), [Serviço](servico.md), [Customização de Serviço](customizacao-servico.md), [Dia de Expediente](dia-de-expediente.md), [Dia da Semana](dia-da-semana.md), [Agendamento](agendamento.md), [Avaliação](avaliacao.md) e [Notificação](notificacao.md)) com confirmações de chaves UUID, campos de DTO, validações e divergências dos 7 contratos REST de controllers.

## 2026-12-09
* **Ingest**: Criadas 3 entidades de domínio ([Categoria de Veículo](categoria-veiculo.md), [Categoria de Serviço](categoria-servico.md) e [Dia da Semana](dia-da-semana.md)) e atualizadas as 11 entidades existentes com atributos, tipos físicos, chaves PK/FK, cardinalidades e divergências dos [Diagramas MER](../fontes/diagrama-mer.md).
* **Ingest**: Criada a entidade [Telefone](telefone.md) (`telefone` e `usuario_telefone`) e atualizadas as 10 entidades existentes com mapeamento físico PostgreSQL e políticas de acesso de Segurança e Controle de Acesso (confirmando [Customização de Serviço](customizacao-servico.md) como `origem: explicita`).
* **Ingest**: Criadas 10 entidades ([Usuário](usuario.md), [Cliente](cliente.md), [Lava-jato](lava-jato.md), [Dia de Expediente](dia-de-expediente.md), [Veículo](veiculo.md), [Serviço](servico.md), [Customização de Serviço](customizacao-servico.md), [Agendamento](agendamento.md), [Avaliação](avaliacao.md) e [Notificação](notificacao.md)) a partir do minimundo e refinadas com regras de negócio e requisitos.
