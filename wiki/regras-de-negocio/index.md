# regras-de-negocio

* [RN-001 Validação de Capacidade Simultânea](rn-001-validacao-capacidade-simultanea.md) - Impede a confirmação de um agendamento quando os atendimentos ativos atingem ou ultrapassam a capacidade simultânea do lava-jato.
* [RN-002 Customização de Serviços por Veículo](rn-002-customizacao-servicos-por-veiculo.md) - Bloqueia a seleção de um serviço cujo preço e duração não estejam customizados para a categoria do veículo escolhido.
* [RN-003 Restrição de Horário de Expediente](rn-003-restricao-horario-expediente.md) - Restringe a realização de agendamentos aos dias da semana e intervalos de horário cadastrados pelo lava-jato.
* [RN-004 Ciclo de Vida do Agendamento](rn-004-ciclo-de-vida-agendamento.md) - Define o status inicial obrigatório do agendamento e quais atores podem realizar cada transição de estado.
* [RN-005 Validação de Veículo Ativo](rn-005-validacao-veiculo-ativo.md) - Impede o agendamento com veículo inativo e bloqueia inativação ou exclusão de veículo com agendamento ativo.
* [RN-006 Unicidade e Validação de Estabelecimento](rn-006-unicidade-validacao-estabelecimento.md) - Exige validação matemática e unicidade do CNPJ de lava-jatos e unicidade global do e-mail para todos os usuários.
* [RN-007 Elegibilidade para Avaliação](rn-007-elegibilidade-avaliacao.md) - Restringe o envio de avaliação a clientes autenticados com agendamento concluído do serviço e veda duplicidade por atendimento.
