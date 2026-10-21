# Configuração

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Configuracao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Configuration) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Configuracion)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Configuracao) para usar o endereço com idioma.

Os endpoints começam vazios e são configurados externamente. As preferências de matching ficam em `matching/settings.json` dentro do diretório de dados. Use a TUI ou `bloom configure`; evite editar arquivos enquanto houver trabalho ativo.

## Aba API

| Campo / chave JSON | Padrão | Limites ou regra |
| --- | --- | --- |
| DAT URL / `dat_url` | vazio | HTTPS; sem credenciais, query ou fragmento |
| Token URL / `token_url` | vazio | Comum à aquisição e renovação |
| Client ID / `client_id` | vazio | Até 256 bytes; sem controles/espaços externos |
| Scope / `scope` | vazio | Opcional; até 2.048 bytes |
| OAuth / `oauth` | `false` | Home usa o fluxo autenticado |
| Bearer / `bearer` | `false` | Configurado pelo prompt `bloom token` |
| Download MiB / `max_download_mib` | 256 | 1–4.096 MiB |
| Decoded MiB / `max_memory_mib` | 512 | 1–4.096 MiB; orçamento de filtros residentes |
| OAuth deadline / `timeout_seconds` | 60 | 1–3.600 s |
| DAT deadline / `download_timeout_seconds` | 600 | 1–3.600 s |
| Body idle / `download_idle_seconds` | 60 | 1–3.600 s |
| Download request / `download_mode` | `single` | `single`, `parallel`, `multipart` |
| Range part MiB / `download_part_mib` | 16 | 1–128 MiB |
| Parallel requests / `download_parallelism` | 4 | 1–16 |
| GET retries / `download_retries` | 2 | 0–5, compartilhados pelo DAT inteiro |
| Form fields / `download_form` | `{}` | Até 16 campos não secretos; 4.096 bytes no total |
| Loopback / `allow_http_loopback` | `false` | HTTP somente em hosts de loopback para testes |

O limite de download conta o corpo transferido; memória máxima do filtro não equivale ao pico total do processo. Leia [Memória e paralelismo](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Memoria-e-paralelismo).

Em Settings, **Tab** percorre e faz scroll pelos campos, setas ou **Space** alteram seletores e **Ctrl+S** salva. Mudanças de DAT, escopo, modo de download ou campos de formulário exigem novo login. Client ID, secret, token URL e chave AES da sessão são alterados saindo com **L** e entrando novamente na Home.

## Aba Rules

| Campo | Padrão | Regra |
| --- | --- | --- |
| Coluna / `rule.column` | `#1` | Nome exato ou índice de base 1 |
| Cabeçalho / `rule.headers` | `true` | CSV |
| Delimitador / `rule.delimiter` | vírgula | Um caractere ASCII ou tab na CLI |
| Transformação / `rule.transform` | `none` | `none`, `sha256`, `sha256-raw` |
| Trim / `rule.trim` | `false` | Afeta lookup; saída preserva a chave original |
| Checkpoint / `checkpoint_rows` | 100.000 | 1–1.000.000 linhas |
| Threads / `threads` | CPUs disponíveis, máximo 32 | 1–256 |

Novos jobs copiam as regras. Jobs existentes preservam sua regra e fingerprint; threads podem ser alteradas quando o job está parado.

## Secrets e Appearance

**Secrets** mostra estado de sessão/token e **Renew token**. Não é um editor de client secret ou chave AES. **Appearance** controla a apresentação; veja [Interface do terminal](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Interface-terminal). Nenhuma dessas preferências deve conter segredos em texto livre.

## Compatibilidade de arquivos

`url` continua aceito como alias de leitura para `dat_url`. `reset_token_url` antigo é lido, mas não é usado para enviar credenciais e é omitido ao salvar. Perfis antigos com destinos diferentes para token e refresh precisam de novo login. Campos desconhecidos em `settings.json` são rejeitados.

**Implementação:** [Settings](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/mod.rs), [validação de URLs](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/source.rs).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
