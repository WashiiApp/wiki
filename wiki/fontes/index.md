# fontes

* [Contrato de API - AgendamentoController](contrato-agendamento-controller.md) - Especificação dos endpoints REST para criação, consulta, filtragem, cancelamento e atualização de status dos agendamentos.
* [Contrato de API - AuthController](contrato-auth-controller.md) - Especificação dos endpoints REST de cadastro de clientes e lava-jatos, login e logout no backend do Washii.
* [Contrato de API - CategoriaServicoController](contrato-categoria-servico-controller.md) - Especificação do endpoint REST público para consulta das categorias de serviço disponíveis no Washii.
* [Contrato de API - CategoriaVeiculoController](contrato-categoria-veiculo-controller.md) - Especificação do endpoint REST público para consulta das categorias de veículo disponíveis no Washii.
* [Contrato de API - ClienteController](contrato-cliente-controller.md) - Especificação dos endpoints REST para consulta e atualização de perfil, foto de perfil e gerenciamento de veículos do cliente.
* [Contrato de API - LavaJatoController](contrato-lava-jato-controller.md) - Especificação dos endpoints REST de busca por proximidade, dados cadastrais, expediente, serviços, avaliações, preços por categoria e horários disponíveis.
* [Contrato de API - NotificacaoController](contrato-notificacao-controller.md) - Especificação dos endpoints REST para consulta paginada ou filtrada de notificações de clientes e lava-jatos e marcação de leitura.
* [Controle de Concorrência Otimista em Agendamentos (ACID e CAP)](acid-cap.md) - Relato técnico da implementação de bloqueio otimista com JPA @Version, retentativas via Spring Resilience e HTTP 409 Conflict nas mudanças de status de agendamentos.
* [Diagramas MER (Modelo Conceitual e Lógico) do sistema Washii](diagrama-mer.md) - Documentação visual em BRMW do Modelo Conceitual e do Modelo Lógico do banco de dados do sistema Washii.
* [Estratégia de Cache Aside do sistema Washii](estrategia-cache-aside.md) - Relato técnico da implementação híbrida de Cache Aside com Redis, Caffeine, serialização Jackson 3 e fallback automático ao banco de dados.
* [Estratégia de Object Storage para Fotos de Perfil](object-store.md) - Relato técnico da adoção de Object Storage compatível com S3 (Supabase Storage) para armazenamento de fotos de perfil de clientes e lava-jatos, substituindo byte[] por URLs públicas.
* [Minimundo do sistema Washii](minimundo.md) - Descrição narrativa do domínio, atores, entidades, relacionamentos e regras principais do sistema Washii.
* [Regras de Negócio do sistema Washii](regras-de-negocio.md) - Especificação das sete regras de negócio (RN01 a RN07) sobre capacidade, serviços, expediente, ciclo de vida, veículos, unicidade e avaliações.
* [Requisitos do sistema Washii](requisitos.md) - Especificação de 25 Requisitos Funcionais (RF01 a RF25) e 5 Requisitos Não Funcionais (RNF01 a RNF05) do sistema Washii.
* [Segurança e Controle de Acesso do sistema Washii](seguranca.md) - Especificação da arquitetura de segurança no banco PostgreSQL com GRANT/REVOKE e Row Level Security (RLS) via Supabase Auth.
* [Caso de Uso UC01 - Realizar Agendamento](uc01-realizar-agendamento.md) - Especificação do caso de uso UC01 descrevendo o fluxo pelo qual um Cliente efetua um agendamento no Washii.
* [Caso de Uso UC05 - Gerenciar Veículos](uc05-gerenciar-veiculos.md) - Especificação do caso de uso UC05 detalhando o gerenciamento de veículos vinculados à conta do Cliente.
* [Caso de Uso UC06 - Gerenciar Serviços](uc06-gerenciar-servicos.md) - Especificação do caso de uso UC06 detalhando o gerenciamento do catálogo de serviços e preços/durações por categoria pelo Lava-jato.
* [Caso de Uso UC10 - Consultar Disponibilidade](uc10-consultar-disponibilidade.md) - Especificação do caso de uso UC10 detalhando a consulta de dias e horários disponíveis pelo Cliente.
* [Caso de Uso UC13 - Gerenciar Status do Agendamento](uc13-gerenciar-status-agendamento.md) - Especificação do caso de uso UC13 detalhando a conclusão e o cancelamento de agendamentos pelo Lava-jato.
* [Caso de Uso UC15 - Consultar Agendamentos do Dia](uc15-consultar-agendamentos-do-dia.md) - Especificação do caso de uso UC15 detalhando a consulta cronológica dos agendamentos do dia pelo Lava-jato.
* [Caso de Uso UC17 - Avaliar Serviço Realizado](uc17-avaliar-servico-realizado.md) - Especificação do caso de uso UC17 detalhando o envio de avaliação de serviço realizado pelo Cliente.
* [Caso de Uso UC19 - Gerar Relatórios Operacionais](uc19-gerar-relatorios-operacionais.md) - Especificação do caso de uso UC19 detalhando filtros, indicadores, exportação e favoritos de relatórios pelo Lava-jato.
