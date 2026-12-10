
**Tema:** Implementar estratégia de Cache Aside

**Resumo:**

Desenvolvimento e aplicação da estratégia de *Cache Aside* utilizando **Redis** (para dados dinâmicos de estabelecimentos, serviços, expedientes e horários disponíveis) e **Caffeine** (para dados estáticos de domínio em memória local). O laboratório focou em otimizar a performance de leitura, proteger o banco de dados relacional contra consultas repetitivas de alta frequência e garantir a consistência dos dados através de uma classe base centralizada (*`BaseRedisCacheService`*) com serialização JSON customizada (Jackson 3) e invalidação imediata por eventos de mutação.

**Atividades realizadas**

1. **Análise e Categorização de Domínio:** Primeiramente foi feito um mapeamento estratégico da natureza operacional das entidades do sistema:

   - **Alta leitura / Baixa escrita:**
     - *Dados cadastrais de Lava Jato:* Informações institucionais e de localização do estabelecimento, acessadas com alta frequência por clientes durante buscas e visualizações de perfil.
     - *Expediente de Lava Jato:* Horários de funcionamento semanais consultados constantemente por clientes e utilizados como base estrutural para o cálculo de disponibilidade.
     - *Serviços de Lava Jatos:* Catálogo comercial de serviços oferecidos pelo estabelecimento, consultado massivamente por usuários na etapa de orçamentos e agendamentos.
     - *Customizações de preço e tempo de serviços por categoria de veículo:* Matriz de variação de valores e durações conforme o tipo de automóvel, consultada com frequência para compor simulações e detalhes dos agendamentos.
     - *Categoria de Veículo, Categoria de Serviço e Dias da Semana:* Dados estruturais e estáticos globais da aplicação, consumidos de forma recorrente e sem alterações em tempo de execução.

   - **Alta leitura / Alta escrita:**
     - *Horários disponíveis:* Dados calculados dinamicamente em tempo real cruzando expedientes, capacidade simultânea e agendamentos ativos, sofrendo forte volatilidade a cada nova marcação.

   - **Baixa leitura / Baixa escrita:**
     - *Avaliações de Serviços:* Histórico de notas e feedbacks deixados por clientes após a conclusão de atendimentos, com volume moderado de consultas e escritas pontuais.
     - *Agendamentos:* Registros transacionais de marcações restritos ao ciclo de vida entre cliente e prestador, atualizados apenas por mudanças esporádicas de status.
     - *Dados Cadastrais de Clientes:* Informações de perfil pessoal acessadas estritamente pelo próprio usuário ou pontualmente por um estabelecimento.
     - *Veículos do Cliente:* Garagem particular de automóveis gerenciada pelo próprio usuário e consultada pontualmente pelo prestador apenas no momento do atendimento.

   - **Baixa leitura / Alta escrita:** Não se aplica.

2. **Criação de Infraestrutura Base:** Implementação da classe abstrata *`BaseRedisCacheService`* para padronizar a leitura, serialização, tratamento tolerante a falhas (fallback para o banco caso o Redis caia) e gerenciamento de TTL.

3. **Implementação dos Serviços de Cache no Redis:**

   - ***`LavaJatoRedisService`***: Cache do perfil cadastral e dados gerais do estabelecimento.
   - ***`ServicoRedisService`***: Cache do catálogo de serviços e preços/durações customizados por categoria de veículo.
   - ***`ExpedienteRedisService`***: Cache dos horários de funcionamento semanais.
   - ***`HorarioDisponivelRedisService`***: Cache dinâmico de horários livres por data, estruturado com TTL curto e invalidação passiva imediata a cada novo agendamento.

4. **Configuração de Cache Local (Caffeine):** Mapeamento de entidades estáticas globais de domínio (*`CategoriaVeiculo`*, *`CategoriaServico`* e *`DiasDaSemana`*) para consumo em memória local do servidor.

**Resultado:**

- Redução drástica nas consultas repetitivas ao banco de dados relacional em rotinas críticas de consulta de catálogos e simulação de horários.
- Aumento expressivo na rapidez das respostas com dados em cache (de segundos para milissegundos em algumas consultas).
- Arquitetura de cache limpa e desacoplada, utilizando namespaces padronizados (*`prefixo::id`*) que facilitam o gerenciamento e a invalidação transacional.
- Implementação híbrida com cache distribuído (Redis) para dados dinâmicos e cache local (Caffeine) para dados estáticos.
- Tolerância a falhas garantida: a indisponibilidade temporária do Redis não impacta o funcionamento da aplicação, realizando o fallback automático para a base de dados.