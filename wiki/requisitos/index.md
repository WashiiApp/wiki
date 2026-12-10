# requisitos

* [RF-001 Permitir cadastro de usuários por perfil](rf-001-cadastro-usuarios-perfis.md) - O sistema deve permitir o cadastro de usuários diferenciando os perfis Cliente e Lava-jato.
* [RF-002 Cadastrar informações básicas de usuário](rf-002-cadastro-informacoes-basicas-usuario.md) - Todo usuário deve cadastrar e-mail, senha, foto de perfil, status ativo, um ou mais telefones e endereço básico.
* [RF-003 Cadastrar dados específicos de lava-jato](rf-003-cadastro-dados-lava-jato.md) - Os estabelecimentos do tipo Lava-jato devem cadastrar CNPJ, razão social, nome fantasia, capacidade simultânea, endereço completo e coordenadas.
* [RF-004 Cadastrar dias de expediente do lava-jato](rf-004-cadastro-dias-expediente.md) - Os Lava-jatos devem cadastrar seus dias de expediente com dia da semana e horários de início e término.
* [RF-005 Cadastrar nome completo do cliente](rf-005-cadastro-nome-cliente.md) - Os usuários do tipo Cliente devem cadastrar seu nome completo.
* [RF-006 Gerenciar veículos do cliente](rf-006-gerenciamento-veiculos-cliente.md) - O Cliente deve poder cadastrar, atualizar e gerenciar um ou mais veículos associados à sua conta.
* [RF-007 Registrar dados e categoria do veículo](rf-007-dados-veiculo.md) - Cada veículo deve conter placa, marca, modelo, cor, categoria e status ativo.
* [RF-008 Gerenciar serviços do lava-jato](rf-008-gerenciamento-servicos-lava-jato.md) - O Lava-jato deve poder cadastrar, atualizar e gerenciar serviços com nome, descrição, status ativo e categoria.
* [RF-009 Customizar preço e duração por categoria de veículo](rf-009-customizacao-preco-duracao-servico.md) - O preço e a duração de cada serviço devem ser customizados por categoria de veículo, indicando inexistência de atendimento quando ausentes.
* [RF-010 Solicitar agendamento de serviços](rf-010-solicitacao-agendamento.md) - O Cliente deve poder solicitar agendamentos escolhendo um veículo, um ou mais serviços, data e hora.
* [RF-011 Calcular preço total e duração total do agendamento](rf-011-calculo-preco-duracao-agendamento.md) - O sistema deve calcular automaticamente o preço total e a duração total do agendamento conforme os serviços e a categoria do veículo.
* [RF-012 Registrar agendamento com status inicial agendado](rf-012-status-inicial-agendamento.md) - O sistema deve registrar todo novo agendamento com o status inicial de agendado.
* [RF-013 Validar capacidade simultânea no agendamento](rf-013-validacao-capacidade-simultanea.md) - O sistema deve impedir a realização de agendamento caso o lava-jato atinja ou ultrapasse sua capacidade simultânea no horário.
* [RF-014 Permitir cancelamento de agendamento pelo cliente](rf-014-cancelamento-agendamento-cliente.md) - O sistema deve permitir que o Cliente cancele um agendamento.
* [RF-015 Permitir alteração de status do agendamento pelo lava-jato](rf-015-alteracao-status-agendamento-lava-jato.md) - O sistema deve permitir que o Lava-jato altere o status de um agendamento para estados como em andamento, concluído ou cancelado.
* [RF-016 Visualizar e filtrar histórico de agendamentos por status](rf-016-historico-agendamentos-filtro-status.md) - Clientes e Lava-jatos devem poder visualizar o histórico de todos os seus agendamentos e filtrá-los por status.
* [RF-017 Visualizar agendamentos do dia corrente ordenados por horário](rf-017-agendamentos-dia-corrente-lava-jato.md) - O Lava-jato deve poder visualizar os agendamentos do dia corrente ordenados cronologicamente por horário.
* [RF-018 Avaliar serviços realizados](rf-018-avaliacao-servicos-cliente.md) - Os Clientes devem poder avaliar os serviços realizados informando nível de satisfação, data e comentário opcional.
* [RF-019 Gerar notificações vinculadas a agendamento](rf-019-geracao-notificacoes-agendamento.md) - O sistema deve gerar notificações vinculadas a um agendamento específico com título, mensagem, data, hora, leitura e remetente.
* [RF-020 Pesquisar lava-jatos por localidade e proximidade](rf-020-pesquisa-lava-jatos-localidade-proximidade.md) - O Cliente deve poder pesquisar estabelecimentos de lava-jato por localidade e proximidade.
* [RF-021 Pesquisar serviços por categorias](rf-021-pesquisa-servicos-categorias.md) - O Cliente deve poder pesquisar serviços de lava-jatos por categorias.
* [RF-022 Pesquisar agendamento por placa do veículo](rf-022-pesquisa-agendamento-placa.md) - O Lava-jato deve poder pesquisar um agendamento específico informando a placa do veículo.
* [RF-023 Integrar mapas e geolocalização para rotas](rf-023-integracao-mapas-geolocalizacao.md) - O sistema deve integrar-se a serviço de mapas e geolocalização para exibir o lava-jato e traçar rotas até o estabelecimento.
* [RF-024 Disponibilizar painel gerencial de relatórios operacionais](rf-024-painel-gerencial-relatorios-lava-jato.md) - O sistema deve disponibilizar um painel gerencial de relatórios operacionais para os estabelecimentos do tipo lava-jato.
* [RF-025 Exibir apenas horários disponíveis do lava-jato](rf-025-exibicao-horarios-disponiveis.md) - O sistema deve exibir ao cliente apenas os horários disponíveis de um lava-jato específico.
* [RNF-001 Implementar backend em Spring Boot](rnf-001-backend-spring-boot.md) - O sistema backend deve ser desenvolvido utilizando o framework Spring Boot.
* [RNF-002 Proteger acesso a dados com Row Level Security](rnf-002-seguranca-rls.md) - O acesso aos dados no banco deve ser protegido por políticas de segurança a nível de linha (Row Level Security - RLS).
* [RNF-003 Utilizar banco de dados PostgreSQL](rnf-003-banco-postgresql.md) - O sistema deve utilizar um banco de dados relacional PostgreSQL.
* [RNF-004 Operar online com comunicação em tempo real](rnf-004-comunicacao-tempo-real.md) - A aplicação web/API deve operar em ambiente online para permitir comunicação em tempo real entre clientes e lava-jatos.
* [RNF-005 Implementar soft delete para preservação de histórico](rnf-005-soft-delete.md) - O sistema deve implementar soft delete para preservar os registros originais no banco de dados e seus históricos.
* [RNF-006 Controlar privilégios de acesso por objeto via GRANT e REVOKE](rnf-006-controle-privilegios-grant-revoke.md) - O banco de dados PostgreSQL deve aplicar controle de privilégios por objeto via GRANT e REVOKE segundo o Princípio do Menor Privilégio para os papéis anon e authenticated.
* [RNF-007 Utilizar Supabase Auth para autenticação e identificação de sessão](rnf-007-autenticacao-supabase-auth.md) - O sistema deve autenticar usuários via Supabase Auth e utilizar a função auth.uid() para identificar o UUID do usuário autenticado nas políticas de segurança do banco.
* [RNF-008 Implementar camada de cache híbrida com estratégia Cache Aside (Redis e Caffeine)](rnf-008-camada-cache-aside-redis-caffeine.md) - O backend deve aplicar Cache Aside com Redis para dados dinâmicos e Caffeine para dados estáticos globais, com serialização JSON e invalidação por mutação.
* [RNF-009 Garantir tolerância a falhas do cache com fallback automático ao banco](rnf-009-tolerancia-falhas-fallback-cache.md) - A indisponibilidade temporária do Redis não deve impactar o funcionamento da aplicação, executando fallback transparente para o PostgreSQL.
