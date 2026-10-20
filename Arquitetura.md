# Arquitetura do MatchPoint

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

Esses contratos vivem neste Wiki junto de suas consequências operacionais: [Memória](https://github.com/osvaldoandrade/matchpoint/wiki/Memoria-e-paralelismo), [Recuperação](https://github.com/osvaldoandrade/matchpoint/wiki/Jobs-e-recuperacao) e [Resultados](https://github.com/osvaldoandrade/matchpoint/wiki/Resultados-e-integridade).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/Glossario-e-FAQ)
