# Laboratório 6 - ACIDE, CAP

Data: 04/11/2026

Tema: Controle de concorrência otimista na mudança de status de agendamentos

## Resumo:

Neste laboratório, foi implementado o controle de concorrência otimista nas alterações de status dos agendamentos da API Washii. A entidade Agendamento passou a possuir um campo de versão gerenciado pelo JPA e pelo Hibernate. Assim, quando duas operações leem o mesmo agendamento e tentam alterá-lo simultaneamente, a primeira gravação válida incrementa a versão e a operação que tentar persistir uma versão antiga é identificada como conflitante.

O controle foi aplicado aos métodos de cancelamento pelo cliente e de atualização de status pelo lava-jato. Os conflitos de versão podem ser repetidos automaticamente por meio do mecanismo de resiliência do Spring. Na nova tentativa, o serviço relê o estado atual e reavalia as regras de negócio. Se o agendamento já tiver sido alterado e a nova transição não for permitida, a operação é recusada. A API informa o conflito por meio do status HTTP 409 Conflict.

## Atividades realizadas

- **Análise do conflito concorrente:** Foi estudado o caso em que duas requisições carregam o mesmo agendamento no status AGENDADO e tentam realizar alterações diferentes, como cancelar pelo cliente e concluir pelo lava-jato. Sem controle de versão, uma alteração poderia sobrescrever a outra sem detectar que o registro já havia sido modificado.
- **Versionamento da entidade:** Foi adicionada à entidade Agendamento a propriedade versao, mapeada com a anotação `@Version` para a coluna correspondente no PostgreSQL. O Hibernate utiliza esse valor ao atualizar a linha e o incrementa quando uma alteração é confirmada. Se a versão existente no banco for diferente da versão lida pela transação, a gravação desatualizada é rejeitada.
- **Proteção das operações de status:** O controle foi aplicado aos métodos `cancelarPeloCliente` e `atualizarStatus`, na classe `AgendamentoService`. Cada método mantém suas validações de autorização e de transição de status. O `AgendamentoRepository` não precisou receber uma consulta especial para realizar a comparação, pois o controle é feito pelo Hibernate a partir da anotação `@Version`.
- **Repetição de conflitos:** Os métodos de alteração de status foram configurados com `@Retryable` para repetir conflitos de bloqueio otimista, com até duas novas tentativas após a tentativa inicial. A repetição se aplica ao conflito de versão, mas não a erros de negócio. Na nova tentativa, o estado atualizado do agendamento é carregado e as regras de transição são verificadas novamente.
- **Ativação da resiliência:** Foi utilizada a classe `ResilienceConfig`, anotada com `@EnableResilientMethods`, para habilitar o suporte do Spring ao mecanismo de repetição configurado nos métodos do serviço.
- **Tratamento das respostas:** O `GlobalExceptionHandler` foi configurado para responder com HTTP 409 Conflict quando um conflito de bloqueio otimista chegar à camada da API. As regras de negócio também usam esse status para comunicar que uma mudança não é mais permitida, como quando uma operação concorrente já alterou o status do agendamento.
- **Testes realizados:** Foram criados testes para verificar a detecção de uma gravação com versão desatualizada, a política de repetição e o tratamento HTTP do conflito. Também foi executado um teste ponta a ponta com duas threads e uma barreira de sincronização, fazendo com que o cancelamento pelo cliente e a conclusão pelo lava-jato tentassem alterar simultaneamente o mesmo agendamento. O teste verifica que uma operação vence, a outra é recusada por regra de negócio e somente uma alteração concorrente incrementa a versão durante o cenário testado.
- **Integração com o cache:** As operações de alteração de status também invalidam o cache de horários disponíveis do lava-jato e da data do agendamento. O Redis apoia a consulta rápida de disponibilidade, enquanto o bloqueio otimista protege a gravação do status no banco relacional.

## Resultado:

O mecanismo evita que uma alteração baseada em uma versão antiga sobrescreva silenciosamente a mudança de status já confirmada por outra operação. Quando há conflito, a operação perdedora tenta novamente e reavalia o estado atualizado; se a transição não for mais válida, a API responde com HTTP 409 Conflict. Os testes realizados confirmaram a detecção de versões desatualizadas, a política de repetição e o comportamento do serviço no cenário concorrente de cancelamento e conclusão.

O bloqueio implementado protege alterações concorrentes na mesma linha de agendamento. Ele não impede, por si só, que duas novas reservas em linhas diferentes ocupem o mesmo horário ou ultrapassem a capacidade simultânea do lava-jato. Esse cenário requer uma estratégia de coordenação adicional na criação das reservas.

Responsável: Eduardo Ferreira da Cunha Melo

Repositório: https://github.com/WashiiApp/api
