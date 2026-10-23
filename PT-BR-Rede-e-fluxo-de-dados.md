# Rede, TLS e fluxo de dados

O executável MatchPoint avaliado realiza a comparação dentro da estação. A fronteira externa do matching compreende **autenticação e download da referência**. As URLs são configuração do operador, sem FQDN produtivo embutido. Esta descrição corresponde ao commit `0399be3e3e33b613cbe89ddc4978a953463928ca`, revisado em 23/10/2026 UTC.

## Arquitetura e fronteiras

```mermaid
flowchart LR
    subgraph LOCAL[Estacao do operador]
        U[Operador]
        C[MatchPoint CLI e TUI]
        I[CSV ou Parquet original]
        J[Copia local do job e checkpoint]
        M[DAT e chave em memoria bloqueada]
        O[Resultado e exportacoes locais]
        L[Log operacional local]
        K[Keychain macOS: CLI explicita]
        U -->|Configuracao e entrada oculta de segredos| C
        I --> C
        C --> J
        J -->|Leitura de registros| C
        M -->|Referencia para comparacao| C
        C --> O
        C -->|Fases, contagens e tempos| L
        K <-->|Credenciais CLI salvas explicitamente| C
    end
    subgraph PROVEDOR[Servico externo do proprietario da referencia]
        A[Endpoint de token]
        D[Endpoint de DAT]
    end
    C -->|HTTPS POST: client_id, client_secret, grant e scope| A
    A -->|Access token, expires_in e refresh opcional| C
    C -->|HTTPS GET ou POST multipart: Bearer e parametros| D
    D -->|PGMENC01 criptografado| M
    subgraph DIST[Distribuicao e ferramentas de build]
        G[GitHub, Rust e registry Cargo]
    end
    G -.->|Instalacao ou atualizacao: fontes e ferramentas| C
```

Figura 1. Componentes e fronteiras do fluxo distribuído. Escopo: CLI/TUI do commit citado, 23/10/2026 UTC. Fonte: [main.rs](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/main.rs), [matching](https://github.com/osvaldoandrade/matchpoint/tree/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching) e [instalador](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/install.sh). Manutenção: mantenedor do MatchPoint.

```mermaid
sequenceDiagram
    actor Operador
    participant Cliente as MatchPoint local
    participant Token as API de token
    participant DAT as API de referencia
    participant Disco as Disco local
    Operador->>Cliente: Client ID, segredo e chave DAT em entrada mascarada
    Cliente->>Token: POST JSON client_credentials por HTTPS
    Token-->>Cliente: Bearer, expires_in, refresh opcional
    Cliente->>DAT: GET com Bearer; Range opcional
    DAT-->>Cliente: Envelope PGMENC01
    Note over Cliente: Autentica AES-GCM e valida referencia em RAM
    Disco->>Cliente: CSV ou Parquet do job
    Note over Cliente: Matching local; nenhuma chamada por registro
    Cliente->>Disco: Checkpoints e resultado
    opt Renovacao explicita ou recuperacao do download
        Cliente->>Token: POST JSON refresh_token no mesmo endpoint
        Token-->>Cliente: Novo access token e refresh opcional
    end
```

Figura 2. Sequência principal em 23/10/2026 UTC. O download também admite POST multipart configurado; o fluxo acima mostra GET. Fonte: [auth.rs](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/auth.rs) e [download.rs](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/download.rs). Manutenção: mantenedor do MatchPoint.

<a id="quais-dados-saem-da-maquina"></a>

## Quais dados saem da máquina

| Requisição | Conteúdo enviado | Conteúdo recebido |
| --- | --- | --- |
| Token, POST JSON | `grant_type`, `client_id`, `client_secret`, `scope` se definido; `refresh_token` na renovação | `access_token`, `token_type`, `expires_in`, refresh opcional |
| DAT, GET único ou em partes | Bearer quando configurado, `Accept`, `Accept-Encoding: identity`, `Range`/`If-Match` quando aplicáveis | Referência, metadados HTTP e envelope criptografado no fluxo operacional |
| DAT, POST multipart opcional | Campos textuais configurados pelo operador; Bearer no header | Referência |
| Matching por registro | **Nenhum envio HTTP de registros** | Não se aplica |

A origem do corpo multipart é `download_form`, não o CSV/Parquet. O validador limita quantidade e comprimento, mas **não identifica semanticamente dados pessoais ou segredos**; o operador deve preencher apenas parâmetros não sensíveis do contrato da referência. Não há mecanismo de upload do dataset nesse formulário. [Construção das requisições](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/download.rs#L43).

A afirmação de não envio cobre `src/main.rs` → `matching::cli` / `matching::ui` → matching local. A [TUI pública delega a matching](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/tui.rs#L678). A biblioteca histórica contém [`httpcall::post_cpf`](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/httpcall.rs), fora desse caminho; incorporar a biblioteca em outro programa exige nova avaliação. Não foi feita captura de tráfego da implantação real.

O cliente não configura exportador remoto de telemetria no fluxo avaliado. Sincronização de pastas, backup, agentes do sistema, proxy com inspeção TLS e compartilhamentos de rede pertencem ao ambiente e podem copiar arquivos independentemente do MatchPoint. Para manter o requisito de processamento local, use diretórios locais fora desses serviços.

## Matriz de rede

| Momento | Destino/FQDN | Protocolo/porta | Necessidade |
| --- | --- | --- | --- |
| Execução | Host de `token_url` — **a preencher pelo proprietário da API** | HTTPS sobre TCP; 443 se a URL não especificar outra porta | Autenticação e renovação OAuth |
| Execução | Host de `dat_url` — **a preencher pelo proprietário da API** | HTTPS sobre TCP; 443 se a URL não especificar outra porta | Download da referência |
| Infraestrutura local | Resolver DNS aprovado | Normalmente UDP/TCP 53, ou mecanismo DNS corporativo | Resolução dos hosts; não é upload de registros |
| Ambiente com proxy | Proxy corporativo aprovado | Host/porta definidos pela organização | Reqwest pode usar configuração de proxy; validar rota efetiva e exclusões |
| Instalação/atualização | `raw.githubusercontent.com` | HTTPS/TCP 443 | Bootstrap público |
| Instalação/atualização | `github.com` | HTTPS/TCP 443 | Código-fonte e releases de ferramentas auxiliares |
| Instalação/atualização | Destinos de assets/redirects do GitHub | HTTPS/TCP 443 | Condicional ao download; confirmar destinos efetivos, como `release-assets.githubusercontent.com`, na política de egress |
| Instalação/atualização | `sh.rustup.rs`, `static.rust-lang.org` | HTTPS/TCP 443 | Rustup e toolchain, quando ausentes |
| Compilação | `index.crates.io`, `static.crates.io` | HTTPS/TCP 443 no registry público padrão | Índice e crates; mirrors corporativos mudam os destinos |
| Preparação do SO | Repositórios do gerenciador de pacotes, Apple Command Line Tools ou distribuição WSL | Conforme ambiente | Condicional; não há uma lista universal embutida no MatchPoint |
| Testes locais | `localhost`, `127.0.0.1`, `::1` | HTTP/TCP em porta de fixture | Apenas teste explícito; não liberar como integração produtiva |

O matching distribuído não exige serviço de escuta ou porta de entrada na estação. HTTP/1.1 e HTTP/2 são suportados pelo cliente configurado; HTTP/3/UDP 443 não é exigido pelo conjunto de features deste projeto. **A aplicação não fixa 443 quando a URL contém porta explícita**: a lista de egress deve refletir a configuração aprovada.

Não transforme os destinos condicionais de build em uma liberação permanente de internet para o matching. Registre separadamente os hosts de execução, de instalação e do ambiente. A API real e seus redirects não foram consultados; redirects do cliente de referência são recusados.

## TLS 1.2 ou superior

**Sim, para o cliente compilado com as dependências bloqueadas desta revisão:** `reqwest` 0.13.5 tem `default-features = false` e a feature `rustls`; `rustls` 0.23.46 oferece TLS 1.2/1.3, com `tls12` habilitada no grafo resolvido. O builder mantém validação de certificado e hostname e não usa opções de aceitação de certificados inválidos. O limite decorre do backend fixado, sem chamada explícita a `min_tls_version` no código do aplicativo. [Cargo.toml](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/Cargo.toml#L24) · [cliente HTTP](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/auth.rs#L348) · [evidência das dependências locais verificadas](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/tls-evidence.json).

URLs externas exigem HTTPS, sem username, password, query ou fragment. O único HTTP aceito requer host loopback e `allow_http_loopback` explícito. A política de redirects é `none`. [Validação de URL](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/source.rs#L80).

O downloader shell usa `curl --proto '=https' --tlsv1.2`; Git, Cargo, Rustup, gerenciadores de pacotes e proxy têm configurações próprias. A revisão do cliente **não confirma** cadeia do certificado, versões habilitadas, cifragem ou terminação TLS da API produtiva. O provedor deve registrar essas evidências para os FQDNs da implantação.

---

[← Dossiê de segurança](PT-BR-Seguranca-e-conformidade) · [Evidências da API](PT-BR-Evidencias-da-API-de-referencia)
