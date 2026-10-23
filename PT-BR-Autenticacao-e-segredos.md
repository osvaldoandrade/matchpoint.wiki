# Autenticação e segredos

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Autenticacao-e-segredos) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Authentication-and-secrets) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Autenticacion-y-secretos)**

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

- Expiração promove renovação no mesmo endpoint quando uma requisição precisa de autorização; não há tarefa de renovação contínua em segundo plano.
- Um DAT 401 permite uma recuperação de autenticação no pedido inicial.
- `invalid_grant` admite uma tentativa de aquisição por client credentials.
- Sign out com **L** encerra a sessão local, sem chamar revogação nem apagar jobs.
- Alterações de perfil invalidam os segredos e o preload residentes; não copiam credenciais automaticamente entre destinos.

O perfil vincula as credenciais e os downloads ao armazenamento, DAT URL, token URL, client ID e escopo. Não forneça um destino diferente de refresh: o cliente não possui esse contrato.

## Expiração, persistência e rotação verificadas

Na revisão de segurança de 22/10/2026 (execução em 23/10 UTC), o [commit `0399be3`](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/auth.rs#L280) implementa:

- **Access token:** permanece na RAM do processo, com prazo do `expires_in` retornado pelo servidor. O cliente aceita de 1 a 604.800 segundos e antecipa a renovação em `min(expires_in / 10, 60)` segundos, usando divisão inteira. Um novo DAT/job solicita aquisição fresca; a recuperação inicial de DAT 401 invalida apenas a geração afetada.
- **Refresh token:** se o servidor devolver um novo valor, substitui o anterior na sessão em RAM ou no Keychain do perfil CLI persistente. `invalid_grant` remove o refresh rejeitado e permite uma tentativa com client credentials. A aplicação não conhece um TTL independente de refresh sem política do provedor.
- **Client secret:** não tem rotação periódica automática no cliente. Em TUI permanece na sessão; a CLI pode salvá-lo explicitamente no Keychain macOS. O provedor define emissão, validade e revogação. O backend de Keychain retorna erro no Linux/WSL; nesses ambientes use a sessão interativa, sem supor cofre persistente implementado.
- **Bearer estático opcional:** persistido no Keychain quando solicitado, sem cronômetro local de expiração/renovação. O serviço remoto controla sua validade. Não equivale ao fluxo OAuth com `expires_in`.
- **Sign out:** limpa a sessão local e a chave DAT; não chama endpoint de revogação nem apaga automaticamente as entradas CLI persistidas no Keychain.

O Bearer é tratado como token opaco: o cliente não faz validação local de claims JWT, issuer ou audience. A API deve validar o token e a autorização da referência. O perfil das credenciais persistidas vincula raiz de armazenamento, URLs, client ID, escopo e parâmetros de download; ele não é autorização server-side.

Para rotacionar o client secret, o responsável solicita uma nova credencial ao provedor, encerra a sessão, informa o novo valor pelo prompt oculto/TUI (ou `matchpoint auth credentials` no macOS), valida aquisição e download com dados sintéticos e pede a revogação da credencial antiga. A coexistência e o prazo de corte dependem do provedor. Ao trocar de perfil, remova entradas antigas do Keychain quando não forem mais necessárias. Não coloque valores no histórico de shell ou em chamado de suporte.

A rotação da chave AES depende da emissão de nova referência pelo proprietário: distribuir a chave por canal aprovado, autenticar a referência correspondente e encerrar a sessão antiga. O cliente não oferece entrega remota automática nem um protocolo de rotação de chaves com o servidor.

`Secret` zera seu próprio buffer ao ser descartado; buffers temporários de JSON/HTTP não recebem garantia universal de bloqueio ou zeragem. Consulte [memória e ciclo de vida](PT-BR-Ciclo-de-vida-dos-dados) e [pendências do provedor](PT-BR-Evidencias-da-API-de-referencia).

## Chave do DAT

Use Base64 padrão com padding que decodifique exatamente **32 bytes**. É a chave AES bruta, sem derivação por senha. O login valida a sintaxe; só a autenticação GCM do DAT confirma a correspondência da chave com a referência.

Uma chave incorreta exige sair e entrar novamente com a chave correta. Falhas de header, comprimento ou SHA são problemas do envelope/transferência e devem ser corrigidas antes de atribuir a falha à chave. Veja [Contrato PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01).

## Limites de proteção

Os mapeamentos de DAT e chave controlados pela aplicação são bloqueados e zerados na liberação normal. Buffers internos de bibliotecas não são todos bloqueados. Entradas, cópias de job e exportações mantêm identificadores originais em disco e não são criptografados pela aplicação. Proteja o armazenamento conforme a sensibilidade dos dados.

**Implementação:** [autenticação de matching](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/auth.rs), [chave e envelope](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
