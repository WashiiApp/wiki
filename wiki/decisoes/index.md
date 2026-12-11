# decisoes

* [DEC-001 Adoção de estratégia de cache híbrida (Redis + Caffeine) em Cache Aside](dec-001-estrategia-cache-hibrida-redis-caffeine.md) - Registro da decisão arquitetural descrita no laboratório de cache de usar Redis para dados dinâmicos/voláteis, Caffeine para domínio estático e exclusão de dados transacionais de baixa leitura.
* [DEC-002 Adoção de bloqueio otimista (@Version) com retentativa para status de agendamento](dec-002-bloqueio-otimista-versao-agendamento.md) - Registro da decisão técnica de proteger mudanças concorrentes de status em Agendamento via controle de concorrência otimista, @Retryable e resposta 409 Conflict.
* [DEC-003 Armazenamento de fotos de perfil em Object Storage S3 (Supabase Storage)](dec-003-armazenamento-fotos-perfil-s3-supabase-storage.md) - Registro da decisão técnica de substituir armazenamento binário (byte[]) por URLs públicas em texto e upload S3 via StorageProvider no bucket fotos-perfil.
