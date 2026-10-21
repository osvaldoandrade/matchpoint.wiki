# Autenticação e segredos

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Autenticacao-e-segredos) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Authentication-and-secrets) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Autenticacion-y-secretos)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Autenticacao-e-segredos) para usar o endereço com idioma.

A integração usa uma URL de token e uma URL de DAT. A URL de token recebe aquisição e renovação; o DAT usa autorização Bearer e entrega um corpo PGMENC01. Não existe requisição HTTP por identificador no fluxo de matching.

## Sessão interativa e CLI

| Dado | Home / TUI | CLI explícita |
| --- | --- | --- |
| Client ID e URLs | Metadados de configuração | Metadados de configuração |
| Client secret e refresh token | Memória da sessão; Home não acessa Keychain | `auth credentials` usa Keychain no macOS |
| Access token | RAM | RAM do processo |
| Bearer estático opcional | Não substitui o login da Home | `bloom token` usa prompt oculto e Keychain |
| Chave AES | Entrada mascarada, memória bloqueada da sessão | Prompt oculto a cada processo |

Client secret, token e chave AES não são argumentos, variáveis de ambiente, campos de formulário multipart, conteúdo de Wiki ou dados de dataset. A chave AES nunca vai para Settings, Keychain, metadados de job ou requisição HTTP.

## Contrato da URL de token

O cliente envia **POST com JSON**, não assume um endpoint OAuth genérico com form encoding. A integração precisa aceitar este contrato:

| Campo | Aquisição | Renovação |
| --- | --- | --- |
| `grant_type` | `client_credentials` | `refresh_token` |
| `client_id` | Identidade configurada | Mesma identidade |
| `client_secret` | Segredo informado no prompt | Segredo do perfil |
| `scope` | Incluído se não vazio | Incluído se não vazio |
| `refresh_token` | Ausente | Token de renovação disponível |

Uma resposta aceita exige HTTP de sucesso, JSON válido, `access_token` utilizável, `token_type` igual a `Bearer` sem distinção de caixa e `expires_in` inteiro entre 1 e 604.800 segundos. `refresh_token` é opcional e pode rotacionar. O corpo é limitado a 64 KiB. HTTP 2xx sozinho não autentica.

## Renovação e vinculação

- Expiração promove renovação no mesmo endpoint.
- Um DAT 401 permite uma recuperação de autenticação no pedido inicial.
- `invalid_grant` admite uma tentativa de aquisição por client credentials.
- Sign out com **L** encerra a sessão local, sem chamar revogação nem apagar jobs.
- Alterações de perfil invalidam os segredos e o preload residentes; não copiam credenciais automaticamente entre destinos.

O perfil vincula as credenciais e os downloads ao armazenamento, DAT URL, token URL, client ID e escopo. Não forneça um destino diferente de refresh: o cliente não possui esse contrato.

## Chave do DAT

Use Base64 padrão com padding que decodifique exatamente **32 bytes**. É a chave AES bruta, sem derivação por senha. O login valida a sintaxe; só a autenticação GCM do DAT confirma a correspondência da chave com a referência.

Uma chave incorreta exige sair e entrar novamente com a chave correta. Falhas de header, comprimento ou SHA são problemas do envelope/transferência e devem ser corrigidas antes de atribuir a falha à chave. Veja [Contrato PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01).

## Limites de proteção

Os mapeamentos de DAT e chave controlados pela aplicação são bloqueados e zerados na liberação normal. Buffers internos de bibliotecas não são todos bloqueados. Entradas, cópias de job e exportações mantêm identificadores originais em disco e não são criptografados pela aplicação. Proteja o armazenamento conforme a sensibilidade dos dados.

**Implementação:** [autenticação de matching](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/auth.rs), [chave e envelope](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
