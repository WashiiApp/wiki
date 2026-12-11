---
type: Requisito Não Funcional
codigo: RNF-011
title: Armazenar fotos de perfil em Object Storage compatível com S3
description: O backend deve armazenar imagens de perfil via interface StorageProvider em Object Storage compatível com S3 (Supabase Storage), persistindo apenas a URL pública textual no banco e no cache.
tags: [requisito-nao-funcional, object-storage, s3, supabase-storage, midia, cache]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Descrição

O backend em [Spring Boot](./rnf-001-backend-spring-boot.md) deve armazenar e gerenciar fotos de perfil de [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md) por meio de [Object Storage](../glossario/object-storage.md) compatível com protocolo S3 (Supabase Storage), eliminando o armazenamento e tráfego de bytes binários (`byte[]`) no [PostgreSQL](./rnf-003-banco-postgresql.md) e nos payloads JSON.[^object-store] (localização: Refatoração do Modelo de Dados e Resultado)

# Critérios de aceitação

* O atributo `fotoPerfil` em [Usuário](../entidades/usuario.md) e os DTOs (`ClienteResponse`, `LavaJatoResponse`, `AtualizacaoLavaJatoRequest`) devem armazenar a URL pública em texto (`String`).[^object-store] (localização: Refatoração do Modelo de Dados e DTOs)
* A integração deve ser abstraída pela interface `StorageProvider` (operações de upload e exclusão) e implementada por `SupabaseStorageProvider` com AWS SDK v2 (`S3Client` e `forcePathStyle(true)`), usando o bucket `fotos-perfil` e encapsulando falhas (`S3Exception`, `SdkClientException`) em `ExternalServiceException`.[^object-store] (localização: Criação de Infraestrutura Base e Configuração S3)
* Os uploads nos endpoints `PATCH /clientes/{id}/foto-perfil` e `PATCH /lavajatos/{id}/foto-perfil` (`multipart/form-data`) devem respeitar o limite máximo de **5 MB** (`max-file-size` e `max-request-size`), rejeitar arquivos nulos/vazios, aceitar apenas os formatos MIME `image/jpeg`, `image/png` e `image/webp` ([RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md)) e gravar nas chaves `clientes/{id}/perfil.{ext}` e `lavajatos/{id}/perfil.{ext}`.[^object-store] (localização: Configuração de Multipart e Implementação nos Serviços e Endpoints)
* A atualização da foto de perfil de um [Lava-jato](../entidades/lava-jato.md) deve invalidar imediatamente seu registro no cache Redis (`lavaJatoCache.invalidarCache(id)`, [RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md)).[^object-store] (localização: LavaJatoService e Resultado)
* **Pendência:** Privacidade de fotos de clientes em bucket público e momento de execução de `DeleteObjectRequest` constam em [PEN-026](../pendencias/pen-026-privacidade-bucket-publico-e-ciclo-exclusao-fotos.md).

# Rastreabilidade

* Suporta [RF-028](./rf-028-atualizacao-cadastral-foto-perfil-conta.md), [RF-002](./rf-002-cadastro-informacoes-basicas-usuario.md) e [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).
* Envolve [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md), [Lava-jato](../entidades/lava-jato.md), [RNF-001](./rnf-001-backend-spring-boot.md), [RNF-003](./rnf-003-banco-postgresql.md) e [RNF-008](./rnf-008-camada-cache-aside-redis-caffeine.md).
* Documentado em [DEC-003](../decisoes/dec-003-armazenamento-fotos-perfil-s3-supabase-storage.md).

[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
