---
type: Fonte
title: Estratégia de Object Storage para Fotos de Perfil
description: Relato técnico da adoção de Object Storage compatível com S3 (Supabase Storage) para armazenamento de fotos de perfil de clientes e lava-jatos, substituindo byte[] por URLs públicas.
categoria: outro
arquivo_original: raw/object_store.md
tags: [fonte, object-storage, s3, supabase-storage, midia, foto-perfil, redis]
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
---

# Documento original

Consulte o [arquivo original](../../raw/object_store.md) (Laboratório 5 - Object Store; período `26/10/2026 - 04/11/2026`; responsável Davson Bruno da Silva Lino; repositório `https://github.com/WashiiApp/api`).

# Resumo

O documento detalha a implementação de [Object Storage](../glossario/object-storage.md) via protocolo S3 para gerenciamento de imagens de perfil no sistema **Washii**:

* **Análise de leitura e escrita:** classifica a foto de perfil de [Lava-jato](../entidades/lava-jato.md) (`lavajatos/{id}/perfil.{ext}`) como **alta leitura / baixa escrita** e a foto de perfil de [Cliente](../entidades/cliente.md) (`clientes/{id}/perfil.{ext}`) como **baixa leitura / baixa escrita**.
* **Refatoração do modelo:** substitui o armazenamento binário (`byte[]`) no atributo `fotoPerfil` de [Usuário](../entidades/usuario.md) (e nos DTOs `LavaJatoResponse`, `ClienteResponse` e `AtualizacaoLavaJatoRequest`) pela **URL pública em texto (`String`)**, removendo tráfego binário do [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md) e do cache Redis.
* **Infraestrutura S3 (`StorageProvider` e `SupabaseStorageProvider`):** desacopla upload e exclusão por meio da interface `StorageProvider`, configurada com AWS SDK v2 (`S3Client`) apontando para o Supabase Storage (`forcePathStyle(true)`), bucket público `fotos-perfil`, limite de upload de **5 MB**, encapsulamento de falhas S3 em `ExternalServiceException` e validação de formatos MIME (`image/jpeg`, `image/png`, `image/webp`).
* **Endpoints e cache:** implementa `PATCH /clientes/{id}/foto-perfil` e `PATCH /lavajatos/{id}/foto-perfil` (`multipart/form-data`), disparando invalidação imediata do cache Redis (`lavaJatoCache.invalidarCache(id)`) ao atualizar a foto de um lava-jato.

# Páginas criadas ou enriquecidas

* **Requisitos e Regras:** [RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md), [RF-028](../requisitos/rf-028-atualizacao-cadastral-foto-perfil-conta.md), [RNF-001](../requisitos/rnf-001-backend-spring-boot.md), [RNF-003](../requisitos/rnf-003-banco-postgresql.md), [RN-013](../regras-de-negocio/rn-013-validacao-unicidade-cpf-padroes-cadastrais.md).
* **Entidades:** [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md), [Lava-jato](../entidades/lava-jato.md).
* **Glossário e Decisões:** [Object Storage](../glossario/object-storage.md), [DEC-003](../decisoes/dec-003-armazenamento-fotos-perfil-s3-supabase-storage.md).
* **Pendências e Sínteses:** [PEN-020](../pendencias/pen-020-invalidacao-cache-ttls-e-compatibilidade-rls.md), [PEN-023](../pendencias/pen-023-divergencias-estruturais-contratos-rest-modelo-dominio.md), [PEN-026](../pendencias/pen-026-privacidade-bucket-publico-e-ciclo-exclusao-fotos.md), [Arquitetura de Cache](../sinteses/arquitetura-cache.md), [Matriz de Rastreabilidade](../sinteses/matriz-rastreabilidade.md).
