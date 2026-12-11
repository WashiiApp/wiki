---
type: Decisão
codigo: DEC-003
title: Armazenamento de fotos de perfil em Object Storage S3 (Supabase Storage)
description: Registro da decisão técnica de substituir armazenamento binário (byte[]) por URLs públicas em texto e upload S3 via StorageProvider no bucket fotos-perfil.
tags: [decisao, arquitetura, object-storage, s3, supabase-storage]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Contexto

Armazenar fotos de perfil como arrays de bytes (`byte[]`) diretamente no banco relacional [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md) e trafegá-las nos payloads JSON aumenta o tamanho dos registros no banco, dos DTOs e do cache distribuído Redis de [Lava-jato](../entidades/lava-jato.md).[^object-store] (localização: Refatoração do Modelo de Dados e Resultado)

# Decisão

Adotar [Object Storage](../glossario/object-storage.md) compatível com protocolo S3 (aguardando validação humana em `verified` para promoção a `stable`):[^object-store] (localização: Criação de Infraestrutura Base e Resultado)

1. Persistir apenas a URL pública em texto (`String`) no atributo `fotoPerfil` de [Usuário](../entidades/usuario.md) e nos DTOs da API.
2. Desacoplar o acesso ao armazenamento pela interface `StorageProvider` (`upload` e `excluir`), implementada em `SupabaseStorageProvider` com AWS SDK v2 (`S3Client`, `forcePathStyle(true)`) apontando para o Supabase Storage (bucket público `fotos-perfil`), encapsulando falhas S3 em `ExternalServiceException`.
3. Padronizar chaves `clientes/{id}/perfil.{ext}` e `lavajatos/{id}/perfil.{ext}`, limitar o upload a **5 MB**, aceitar apenas `image/jpeg`, `image/png` e `image/webp`, e invalidar o cache Redis do lava-jato após atualização da foto.

# Alternativas consideradas

* Armazenamento binário (`byte[]`) direto no PostgreSQL e nos payloads JSON (substituída por onerar banco, rede e cache Redis).[^object-store] (localização: Refatoração e Resultado)
* Acoplamento direto dos serviços de negócio ao SDK de um provedor específico (descartada em favor da interface `StorageProvider` para facilitar migração entre provedores compatíveis com S3).[^object-store] (localização: Resultado, item 3)

# Responsável e data

* Davson Bruno da Silva Lino — Laboratório 5 (`26/10/2026 - 04/11/2026`), documentado em [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md) (pendente de confirmação `human:` para promoção e resolução de [PEN-026](../pendencias/pen-026-privacidade-bucket-publico-e-ciclo-exclusao-fotos.md)).

# Rastreabilidade

* Origina [RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md) e atualiza [Usuário](../entidades/usuario.md), [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md).

[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
