# Arquitetura do MatchPoint

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Arquitetura) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Architecture) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Arquitectura)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Arquitetura) para usar o endereço com idioma.

MatchPoint é uma aplicação local com CLI e TUI sobre o mesmo serviço de matching. A rede obtém token e uma referência DAT; os identificadores do dataset são comparados **localmente**, sem chamadas HTTP por registro.

```mermaid
flowchart TB
    O[Operador] --> UI[TUI e CLI]
    UI --> S[Serviço de matching]
    S --> I[Cópia e validação CSV ou Parquet]
    I --> J[(Job e checkpoint em disco)]
    S --> A[OAuth]
    A --> P[Endpoint de token]
    S --> D[Download DAT limitado]
    D --> R[Endpoint DAT]
    D --> G[PGMENC01 e AES-GCM]
    G --> V[Validar PGMBLOOM]
    V --> M[Referência imutável em RAM bloqueada]
    I --> C[Coordenador de leitura e ordem]
    M --> W[Pool de workers]
    C --> W
    W --> C
    C --> J
    J --> F[Publicação atômica do resultado]
```

## Limites e responsabilidades

| Área | Responsabilidade | Código |
| --- | --- | --- |
| Entrada do executável | Selecionar comandos atuais, logging e terminal | [main](https://github.com/osvaldoandrade/matchpoint/blob/main/src/main.rs) |
| CLI | Opções, prompts ocultos e destinos de saída | [matching/cli](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/cli.rs) |
| TUI | Login, navegação, formulários, atividade e jobs | [matching/ui](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/ui.rs) |
| Configuração | Limites, regras e metadados externos | [matching/mod](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/mod.rs) |
| Autenticação | Perfil, tokens e renovação limitada | [matching/auth](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/auth.rs) |
| Transferência | HTTP, retries e recuperação exata | [matching/download](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/download.rs) |
| Referência | GCM, formatos, RAM e ownership | [crypto](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs), [source](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/source.rs) |
| Dados | CSV/Parquet, representação e saída da chave | [dataset](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/dataset.rs), [rules](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/rules.rs) |
| Execução | Pin, checkpoint, pool e publicação | [jobs](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/jobs.rs), [parallel](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/parallel.rs), [output](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/output.rs) |

Há componentes de processamento remoto/SQLite mantidos na biblioteca para compatibilidade e testes. Eles não definem os comandos de matching roteados por `src/main.rs` e não devem ser usados como descrição do fluxo atual.

## Invariantes de projeto

- Um job fixa entrada, regra, referência e destino; retomada não muda silenciosamente essa identidade.
- Todos os workers compartilham uma alocação imutável de filtro.
- Ordem e duplicatas sobrevivem ao paralelismo.
- Erros de entrada, transporte, GCM, checksum ou regra encerram a operação antes da publicação completa.
- DAT baixado e referência decodificada não são cacheados em disco.
- Credenciais e preload são vinculados ao perfil exato de origem/autenticação.
- Publicação e exportação preservam destinos existentes.

## Decisões e consequências

O Bloom reduz o custo de representação, mas positivos são probabilísticos. O pin de snapshot oferece consistência de retomada, mas exige a disponibilidade daquele snapshot depois de reiniciar. RAM bloqueada protege os mapeamentos controlados, mas o carregamento falha se o sistema negar `mlock`. Entrada e checkpoints duráveis permitem recuperação, mas exigem espaço em disco e proteção dos identificadores originais.

Esses contratos vivem neste Wiki junto de suas consequências operacionais: [Memória](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Memoria-e-paralelismo), [Recuperação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao) e [Resultados](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Resultados-e-integridade).

## Decisão: instalação por código-fonte e WSL2

**Contexto.** A aplicação depende de locks e memória bloqueada Unix. O código é público no GitHub e a instalação deve começar com um comando de terminal. O objetivo é permitir instalação por comando sem alterar dados ou custódia das credenciais.

**Decisão.** Distribuir somente `install.sh` e `install.ps1` em um repositório de bootstrap acessível. O instalador Unix clona a aplicação, usa Rust exato e Cargo.lock e publica comandos por usuário. Windows usa Ubuntu no WSL2, escolha explícita para conservar o comportamento Unix. O instalador é opt-in; não roda na inicialização da aplicação.

**Alternativas.** Um `.exe` nativo exige portar locks e memória; pacotes assinados por plataforma exigem uma esteira distinta. Continuam fora deste fluxo. O repositório dedicado aos scripts mantém um endereço de distribuição separado do código da aplicação.

**Invariantes e limites de confiança.** O usuário confia nos scripts, no código aprovado, no toolchain Rust, nos registros de dependências e nas distribuições oficiais das ferramentas. Arquivos são obtidos por HTTPS com timeout; GitHub CLI e CMake têm versão fixada e checksum antes da extração. O login usa o fluxo padrão do GitHub; nenhum segredo é argumento do instalador. Git e Cargo podem usar a configuração que o usuário já possui. Não há compilação privilegiada, coleta de telemetria ou alteração de dados de jobs.

**Modelo de ameaças.** Os ativos são os executáveis/clone do usuário, seus perfis de shell, credenciais Git e os dados da aplicação. O adversário considerado é uma origem não autorizada, download corrompido ou caminho preexistente incompatível. O prefixo deve ser privado e pertencer ao usuário instalador; outro processo com o mesmo UID pode alterar seus arquivos. A conta mantenedora do bootstrap, os upstreams oficiais, o Git/Cargo e a configuração local permanecem limites de confiança. Checksum obtido no mesmo upstream detecta corrupção, mas não é assinatura independente contra comprometimento desse upstream.

| Categoria | Tratamento |
| --- | --- |
| Spoofing | HTTPS e autenticação GitHub quando o ambiente exigir acesso autorizado |
| Tampering | Checksums de ferramentas, Cargo.lock, identidade de commit, ownership e recusa de symlinks |
| Repudiation | Recibo local de commit/Rust e status por fase; não constitui trilha assinada |
| Information disclosure | Login GitHub padrão; instalador não recebe segredos do DAT; diagnóstico sem credenciais |
| Denial of service | Download com timeout, lock exclusivo de instalação e repetição manual após falha |
| Elevation of privilege | sudo restrito a pacotes de sistema; Cargo e aplicação executam como usuário normal |

**Consequências.** A primeira compilação usa rede, CPU, memória e disco. Pacotes de sistema podem pedir sudo; macOS/WSL podem exigir uma etapa interativa e repetição do comando. Instalações têm namespace marcado, clone gerenciado e versões por commit. Diretórios sem ownership, symlinks de destino e executáveis alheios são recusados. O código novo só substitui o executável depois de compilar e responder a `--version`.

**Operação e reversão.** A saída registra fase, status e duração; o recibo registra commit e Rust. Não existe serviço permanente de instalação, dashboard ou alerta remoto. A reversão recompila um commit aprovado com `--ref`; uma falha de build mantém o executável anterior. Uma mudança no instalador é revertida por commit normal, sem reescrever o histórico. Detalhes estão em [Instalação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao).

### Autorização de publicação de 20/10/2026

O mantenedor aprovou expressamente esta publicação com a resposta **“Autorizo.”**, após receber o escopo do [PR #1](https://github.com/osvaldoandrade/matchpoint/pull/1), commit `f2ed73d`, e o registro de riscos. A autorização abrange o merge, a distribuição dos scripts e a atualização deste Wiki. Ao confirmar a visibilidade final, o mantenedor escolheu expressamente **“Manter público”** para o código da aplicação.

A exceção pontual dispensa, nesta publicação, as duas aprovações humanas (uma sênior/CODEOWNER) e a comprovação completa das metas de cobertura estrutural de 90% das alterações/85% do pacote e mutação de 70%. Essas métricas não foram medidas; sete mutantes comportamentais detectados são uma amostra, sem equivalência a um score completo.

A [execução de CI aprovada](https://github.com/osvaldoandrade/matchpoint/actions/runs/39526526876) passou em macOS, Linux, PowerShell Windows e segurança. Foram validados builds e instalações reais em macOS/Linux, 19 contratos do instalador, cinco contratos PowerShell e 253 testes Rust por plataforma. Não houve instalação completa em um host Windows/WSL real. A publicação entrou em `main` pelo commit `8f0b56c`, após o CI do commit `4c81e67` passar. A exceção não altera a política para alterações futuras.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
