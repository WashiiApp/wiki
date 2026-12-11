# Laboratório 5 - Object Store

Laboratório - Object Storage Data: 26/10/2026 - 04/11/2026

Tema: Implementar estratégia de Object Storage para gerenciamento de arquivos e mídias

Análise e Categorização de Armazenamento no Domínio: Primeiramente foi feito um mapeamento das entidades do sistema que demandam armazenamento de arquivos de mídia (imagens de perfil) e do impacto de leitura/escrita desses recursos:

## Alta leitura / Baixa escrita:

Foto de perfil de Lava Jato (`lavajatos/{id}/perfil.{ext}`): Imagem institucional do estabelecimento retornada junto aos dados cadastrais (`LavaJatoResponse`), acessada com alta frequência por clientes durante buscas e visualizações de perfil e atualizada esporadicamente pelo estabelecimento.

## Baixa leitura / Baixa escrita:

Foto de perfil de Cliente (`clientes/{id}/perfil.{ext}`): Imagem de perfil pessoal retornada nos dados cadastrais do cliente (`ClienteResponse`), acessada na visualização da própria conta e atualizada pontualmente pelo usuário.

## Alta leitura / Alta escrita:

Não se aplica para arquivos de mídia no escopo atual.

## Baixa leitura / Alta escrita:

Não se aplica.

## Refatoração do Modelo de Dados e DTOs:

Alteração do atributo `fotoPerfil` na entidade base `Usuario` (herdada por `Cliente` e `LavaJato`) e nos respectivos DTOs (`LavaJatoResponse`, `ClienteResponse` e `AtualizacaoLavaJatoRequest`), substituindo o armazenamento binário bruto (`byte[]`) pelo armazenamento da URL pública em texto (`String`).

## Criação de Infraestrutura Base e Configuração S3:

- **StorageProvider:** Criação da interface de contrato contendo as operações de upload e excluir, desacoplando a regra de negócio da implementação específica do provedor de nuvem.
- **S3Config:** Configuração do cliente oficial AWS SDK v2 (`software.amazon.awssdk:s3` / `S3Client`) apontando para o endpoint S3-compatível do Supabase Storage (`https://<project-ref>.storage.supabase.co/storage/v1/s3`) com `forcePathStyle(true)`, suportando autenticação via credenciais S3 dedicadas (`AwsBasicCredentials`) ou credenciais de sessão do projeto (`AwsSessionCredentials`).
- **SupabaseStorageProvider:** Implementação concreta do `StorageProvider` utilizando `PutObjectRequest` e `DeleteObjectRequest` para gerenciar os objetos no bucket público (`fotos-perfil`), construindo a URL pública de acesso e encapsulando falhas de comunicação (`S3Exception` e `SdkClientException`) na exceção de domínio `ExternalServiceException`.
- **Configuração de Multipart e Ambiente:** Definição do limite de upload de arquivos para 5MB (`max-file-size` e `max-request-size`) e mapeamento das variáveis de ambiente do bucket e endpoint S3 no `application.yaml` e `.env.example`.

## Implementação nos Serviços e Endpoints da API:

- **ClienteService e ClienteController:** Implementação do endpoint `PATCH /clientes/{id}/foto-perfil` (`multipart/form-data`) e da rotina `atualizarFotoPerfil`, com validação de arquivo nulo ou vazio, restrição de formatos permitidos (`image/jpeg`, `image/png` e `image/webp`), padronização do caminho do objeto (`clientes/{id}/perfil.{ext}`) e persistência da URL pública retornada.
- **LavaJatoService e LavaJatoController:** Implementação do endpoint `PATCH /lavajatos/{id}/foto-perfil` (`multipart/form-data`) e da rotina `atualizarFotoPerfil`, aplicando as validações de conteúdo e tipo MIME, envio para o caminho padronizado (`lavajatos/{id}/perfil.{ext}`), atualização da URL no banco de dados e invalidação imediata do registro no cache Redis (`lavaJatoCache.invalidarCache(id)`).
- **Testes Unitários e Qualidade de Código:** Criação de testes automatizados em `SupabaseStorageProviderTest`, `ClienteServiceTest` e `LavaJatoServiceTest` (validando upload S3, exclusão, rejeição de arquivos vazios/formatos inválidos e invalidação de cache) e correção de alertas de análise estática do Qodana em `LavaJatoService` e `CadastroLavaJatoRequest`.

## Resultado:

- Remoção do tráfego e armazenamento de arrays de bytes (`byte[]`) no banco de dados PostgreSQL e nos payloads JSON de requisições e respostas, passando a trafegar apenas a URL pública da imagem.
- Redução do tamanho dos objetos serializados no banco relacional e no cache Redis de perfil de Lava Jato.
- Arquitetura de armazenamento de arquivos desacoplada por meio da interface `StorageProvider` e padronizada sob o protocolo S3 (`S3Client`), facilitando a manutenção e eventual migração entre provedores compatíveis com S3.
- Sincronização garantida com a camada de cache distribuído: a atualização da foto de perfil de um Lava Jato invalida automaticamente o cache correspondente no Redis.

Responsável: Davson Bruno da Silva Lino

Repositório: https://github.com/WashiiApp/api
