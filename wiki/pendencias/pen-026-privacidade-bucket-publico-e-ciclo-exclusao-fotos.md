---
type: Pendência
codigo: PEN-026
title: Privacidade de fotos de clientes em bucket público e ciclo de exclusão no Object Storage
description: O Object Storage usa bucket público fotos-perfil também para clientes e implementa DeleteObjectRequest, mas não define quando objetos antigos ou de contas removidas são apagados.
origem: derivada
status: draft
generated: { by: gemini/gemini-4, at: 2026-12-11T08:45:00-03:00 }
verified: []
sources:
  - { id: object-store, resource: /fontes/object-store.md, title: Estratégia de Object Storage para Fotos de Perfil }
  - { id: seguranca, resource: /fontes/seguranca.md, title: Segurança e Controle de Acesso }
  - { id: contrato-lava-jato-controller, resource: /fontes/contrato-lava-jato-controller.md, title: Contrato de API - LavaJatoController }
---

# Pergunta

1. As fotos de perfil de [Cliente](../entidades/cliente.md) (`clientes/{id}/perfil.{ext}`) devem permanecer no bucket público `fotos-perfil` (acessíveis por URL pública direta sem autenticação) ou ser movidas para bucket privado com URLs assinadas (*signed URLs*), considerando o isolamento de dados privados em [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)?
2. Quando ocorre exclusão física no Object Storage (`DeleteObjectRequest` via `StorageProvider`):
   * Ao enviar nova foto com extensão diferente (ex.: trocar `perfil.png` por `perfil.jpg`), o sistema exclui automaticamente o objeto anterior para evitar arquivos órfãos?
   * Existe ou haverá endpoint para o usuário remover sua foto de perfil (voltando `fotoPerfil` para `null`)?
   * Ao acionar `DELETE /lavajatos/{id}` ([RF-028](../requisitos/rf-028-atualizacao-cadastral-foto-perfil-conta.md)), o objeto no Storage é excluído ou preservado caso a conta utilize [soft delete](../glossario/soft-delete.md) ([RNF-005](../requisitos/rnf-005-soft-delete.md))?

# Onde surgiu

* [Estratégia de Object Storage para Fotos de Perfil](../fontes/object-store.md) (Criação de Infraestrutura Base e Implementação nos Serviços) — utiliza o bucket público `fotos-perfil` tanto para `lavajatos/{id}/perfil.{ext}` quanto para `clientes/{id}/perfil.{ext}`, e implementa `DeleteObjectRequest` em `SupabaseStorageProvider` sem detalhar o gatilho de exclusão nos serviços de aplicação.
* [Segurança e Controle de Acesso](../fontes/seguranca.md) (Seção 2 e 3.A) — bloqueia acesso anônimo aos dados de `usuario` e `cliente`, tornando os dados pessoais privados ([RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md)).
* [Contrato de API - LavaJatoController](../fontes/contrato-lava-jato-controller.md) — define `DELETE /lavajatos/{id}` sem detalhar limpeza de mídia no Object Storage.

# Opções

1. Manter o bucket público `fotos-perfil` para [Lava-jato](../entidades/lava-jato.md) (vitrine pública, [RN-008](../regras-de-negocio/rn-008-acesso-publico-vitrine-catalogo.md)) e adotar bucket privado com URL assinada (ou assumir publicidade explícita) para [Cliente](../entidades/cliente.md); além disso, acionar `StorageProvider.excluir` ao substituir foto por outra extensão e definir política explícita de remoção de mídia em exclusão/desativação de conta.
2. Manter ambos os perfis no bucket público `fotos-perfil` (com chave contendo UUID, dificultando enumeração) e acionar `DeleteObjectRequest` apenas na troca de foto ou em remoção explícita da conta.

# Impacto

Afeta a privacidade de imagens pessoais de clientes frente a [RN-009](../regras-de-negocio/rn-009-isolamento-dados-privados-titularidade.md) / LGPD, o acúmulo de objetos órfãos no Supabase Storage e a coerência com [RNF-005](../requisitos/rnf-005-soft-delete.md) na desativação de contas.
