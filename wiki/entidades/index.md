# entidades

* [Agendamento](agendamento.md) - Reserva de horário em um Lava-jato associando um veículo e um ou mais serviços, com cálculo de preço, duração e ciclo de status.
* [Avaliação](avaliacao.md) - Feedback publicado por um Cliente autenticado sobre um Serviço realizado em um Agendamento concluído.
* [Categoria de Serviço](categoria-servico.md) - Tabela de domínio que agrupa os serviços oferecidos pelos lava-jatos por categoria funcional.
* [Categoria de Veículo](categoria-veiculo.md) - Tabela de domínio que classifica os tipos de veículo para cadastro e precificação customizada de serviços.
* [Cliente](cliente.md) - Especialização de Usuário que possui nome completo, gerencia veículos, solicita agendamentos e avalia serviços.
* [Customização de Serviço](customizacao-servico.md) - Registro de preço e duração de um Serviço para uma categoria específica de veículo.
* [Dia da Semana](dia-da-semana.md) - Tabela de domínio que enumera os dias da semana associados ao expediente dos lava-jatos.
* [Dia de Expediente](dia-de-expediente.md) - Registro de funcionamento semanal de um Lava-jato com dia da semana e horários de início e término.
* [Lava-jato](lava-jato.md) - Especialização de Usuário que representa o estabelecimento prestador de serviços com capacidade simultânea, endereço completo e expediente.
* [Notificação](notificacao.md) - Mensagem ou alerta vinculado a um Agendamento específico e trocado entre Cliente e Lava-jato.
* [Serviço](servico.md) - Serviço oferecido por um Lava-jato, com preço e duração customizados por categoria de veículo.
* [Telefone](telefone.md) - Registro normalizado de número de telefone de contato vinculado a um Usuário por meio da tabela associativa usuario_telefone.
* [Usuário](usuario.md) - Conta base do sistema Washii, especializada nos perfis Cliente ou Lava-jato.
* [Veículo](veiculo.md) - Automóvel ou motocicleta gerenciado por um Cliente e associado a agendamentos.
