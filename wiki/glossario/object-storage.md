---
type: Termo
title: Object Storage
description: Arquitetura de armazenamento de arquivos e mídias como objetos em buckets endereçáveis por URL, desacoplada do banco de dados relacional.
tags: [glossario, arquitetura, armazenamento, s3, midia]
origem: explicita
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
---

# Definição

Estratégia de armazenamento externo de arquivos e mídias (como imagens de perfil) em *buckets* acessados por protocolo compatível com S3, mantendo apenas a referência textual (URL pública) persistida no banco relacional [PostgreSQL](../requisitos/rnf-003-banco-postgresql.md) e trafegada nos payloads JSON da API.[^object-store] (localização: Tema, Refatoração do Modelo de Dados e Resultado)

No projeto **Washii**, é utilizado por meio do Supabase Storage (endpoint S3-compatível via AWS SDK v2 `S3Client`) para armazenar as fotos de perfil de [Cliente](../entidades/cliente.md) e [Lava-jato](../entidades/lava-jato.md) no bucket `fotos-perfil` ([RNF-011](../requisitos/rnf-011-armazenamento-objetos-s3-fotos-perfil.md)).[^object-store] (localização: Criação de Infraestrutura Base e Configuração S3)

[^object-store]: [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md)
