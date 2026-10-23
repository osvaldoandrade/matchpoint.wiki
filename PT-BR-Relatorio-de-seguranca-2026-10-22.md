# Relatório de segurança — 22/10/2026

O MatchPoint no commit [`0399be3e3e33b613cbe89ddc4978a953463928ca`](https://github.com/osvaldoandrade/matchpoint/tree/0399be3e3e33b613cbe89ddc4978a953463928ca) apresentou **zero vulnerabilidades conhecidas e zero avisos no Cargo Audit**, **zero achados no Gitleaks** e **14 alertas brutos no Semgrep**. A triagem manteve cinco alertas de endurecimento do CI, descartou um alerta de injeção e classificou oito como informativos sem exploração confirmada. Isso não demonstra ausência de vulnerabilidades desconhecidas.

## Identidade, escopo e data

| Campo | Valor |
| --- | --- |
| Projeto/pacote | MatchPoint / `pgm-data` 0.1.0 |
| Código | `0399be3e3e33b613cbe89ddc4978a953463928ca`, checkout limpo e igual ao `main` remoto consultado |
| Árvore Git | `0ed42be2bfd3f4166f60e90456ebf6f4d5a2d0e8` |
| SHA-256 do Cargo.lock | `d6211b1251cf91b5272a2ec9e78c7b1e17db9e4877169aeadf709c35d26565dd` |
| Janela dos scanners e testes | 23/10/2026, 00:20:46–00:23:49 UTC; noite de 22/10/2026 em Brasília |
| Ambiente local | macOS 26.5.1, ARM64, Rust/Cargo 1.94.0 |
| Cobertura | Snapshot versionado, histórico Git local, Cargo.lock completo e revisão dos caminhos de autenticação, rede, armazenamento, logs e instalação |
| Responsabilidade | Mantenedor do MatchPoint: código e correções; proprietário da API: servidor; implantador: controles do host e aceite |

## Resultados reproduzíveis

| Verificação | Versão/escopo | Resultado |
| --- | --- | --- |
| Cargo Audit | 0.22.2; 393 entradas no lockfile, incluindo o pacote local e 392 crates externos | 0 vulnerabilidades; 0 avisos; saída 0 |
| RustSec | 1.349 advisories; commit `640bf5a9f06e66d8721e8772766531fe77c8630d`; último commit da base em 22/10/2026 10:49:47 UTC | Base atualizada nesta execução; nenhuma exceção/ignore informado |
| Semgrep CE | 1.182.0; packs `p/rust`, `p/python`, `p/github-actions`; 173 regras executadas em 90 arquivos | 14 alertas; 0 erros de parsing; saída 0 em modo de coleta, sem `--error` |
| Gitleaks | 8.30.1; snapshot versionado e histórico Git local; redaction 100% | 0 achados em ambos |
| Clippy | Toolchain 1.94.0; todos os targets/features do projeto compiláveis no host | Aprovado com `-D warnings` |
| ShellCheck | 0.11.0, `install.sh` | 0 achados |
| Formatação/sintaxe | `cargo fmt --check`, `bash -n install.sh` | Aprovados |
| Testes Rust | `cargo test --locked --offline --all-targets --all-features` | 256 aprovados, 0 falhas, 0 ignorados |
| Testes do instalador | `python3 tests/installers.py` | 19 aprovados |
| CI do mesmo commit | [Execução 39537392705](https://github.com/osvaldoandrade/matchpoint/actions/runs/39537392705), concluída em 21/10/2026 03:17:15 UTC | Security, macOS, Ubuntu e bootstrap Windows aprovados |

A primeira execução local de testes encontrou bloqueio do sandbox ao abrir servidores de fixture em loopback (`PermissionDenied`). A repetição com essa restrição removida aprovou todos os testes. A execução de CI acima é anterior aos scanners locais deste relatório; os horários não devem ser confundidos.

## Triagem dos alertas SAST

| Quantidade | Regra/local | Classificação e fundamento |
| --- | --- | --- |
| 5 | `github-actions-mutable-action-tag`; [ci.yml, linhas 18, 19, 39, 46 e 47](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/.github/workflows/ci.yml#L18) | **Endurecimento pendente.** `actions/checkout@v4` e `dtolnay/rust-toolchain@1.94.0` são referências mutáveis. Fixar SHAs completos. Não há evidência de comprometimento. |
| 1 | `dangerous-subprocess-use-tainted-env-args`; [interrupt_download.py:101](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/examples/interrupt_download.py#L101) | **Falso positivo para injeção de shell.** A chamada usa lista de argumentos, sem shell. O operador escolhe deliberadamente o executável de diagnóstico. Isso não valida um executável fornecido por terceiro. |
| 4 | `args`/`args-os`; `examples/matching_diagnose.rs:13`, `examples/matching_review.rs:47`, `examples/ui_review.rs:287`, `src/cli.rs:44` | **Informativos.** São entradas esperadas de CLI/exemplos. A ocorrência da API de argumentos, isoladamente, não demonstra vazamento ou injeção. |
| 1 | `args-os`; `src/matching/cli.rs:223` | **Informativo.** O parser do executável trata argumentos e rejeita opções que tentam transportar segredos. Não há exploração confirmada pelo alerta. |
| 1 | `temp-dir`; `src/bin/pgm-bench.rs:30` | **Informativo.** Benchmark usa nome UUID e dados sintéticos. Não é armazenamento de dados reais do fluxo operacional. |
| 1 | `current-exe`; `src/tui/appearance.rs:65` | **Informativo.** Relançamento para aparência do terminal no mesmo contexto do usuário; não foi identificada elevação de privilégio nessa ocorrência. |
| 1 | `current-exe`; `src/disk.rs:150` | **Informativo em teste.** O teste relança a si mesmo para isolar a umask entre processos; código sob `cfg(test)`. |

O arquivo JSON preserva as severidades originais do scanner; a classificação acima é a revisão contextual. Um exit code zero do Semgrep sem `--error` não significa ausência de alertas. Não foram adicionadas supressões para alterar o resultado.

## Revisão manual e lacunas

**Correção já incorporada:** a criação inicialmente ampla de temporários externos de resultado/DAT, identificada na análise de 21/10, foi corrigida no [PR #3](https://github.com/osvaldoandrade/matchpoint/pull/3), presente no commit avaliado. A implementação usa criação exclusiva com modo Unix `0600`; os testes cobrem cinco umasks, arquivo existente e symlink. A conclusão se restringe aos caminhos corrigidos, não a toda criação de arquivo no projeto. [Implementação e testes](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/disk.rs#L99).

**Distribuição:** além das cinco referências de Actions, a imagem Gitleaks usa tag sem digest. O instalador usa `main` por padrão e não verifica assinatura do código ou do binário. Checksums e identificação de commit não comprovam, isoladamente, autoria. [Controles e próximos passos](PT-BR-Distribuicao-e-atualizacoes-seguras).

**Dados e operação:** a aplicação mantém entrada e resultados em claro no disco, sem TTL automático. O host precisa controlar criptografia de volume, acesso e retenção. A revisão dos eventos próprios encontrou metadados operacionais sem linhas, tokens ou chaves; não existe sanitização universal de qualquer texto que um componente futuro possa registrar. [Detalhamento](PT-BR-Ciclo-de-vida-dos-dados).

**API:** nenhum pentest, inspeção autenticada, captura de tráfego de produção ou medição TLS do provedor ocorreu nesta avaliação. Não há FQDN produtivo fixado no código. [Pendências externas](PT-BR-Evidencias-da-API-de-referencia).

## Limites da análise

O Semgrep executou **11 regras Rust**; os demais conjuntos atendem Python/Bash/YAML. Quatorze arquivos foram omitidos por padrões de ignore; formatos binários e PowerShell não receberam SAST equivalente. Os paths efetivamente analisados constam no JSON. Essa cobertura não equivale a análise exaustiva de fluxo interprocedural, auditoria criptográfica independente ou prova formal.

Cargo Audit verifica advisories conhecidos de crates. Ele não substitui avaliação de malware, SBOM recursivo de todo código C/assembly incorporado, vulnerabilidades do sistema operacional ou pentest. Não houve fuzzing prolongado, teste sob conta adversária distinta, auditoria independente ou validação SGX/DCAP. O checkout avaliado não é a implementação SGX de trabalho separada.

## Arquivos de evidência

- [Cargo Audit JSON](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/cargo-audit.json)
- [Semgrep JSON com paths relativos](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/semgrep.json)
- [Gitleaks: snapshot](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/gitleaks-source.json) e [histórico](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/gitleaks-history.json)
- [Comandos, versões, horários e códigos de saída](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/verification.json)
- [Saída dos testes](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/tests.txt)
- [Hashes SHA-256 dos anexos](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/SHA256SUMS)

Os paths locais foram normalizados antes da publicação. Dados e severidades dos achados foram preservados. Os hashes identificam os anexos; não são assinatura de autenticidade.

## Reproduzir em checkout limpo do commit citado

```sh
cargo audit --file Cargo.lock --json > cargo-audit.json
cargo metadata --locked --format-version 1 > metadata.json
semgrep scan --oss-only --metrics=off --disable-version-check --config p/rust --config p/python --config p/github-actions --json --output semgrep.json .
gitleaks git --redact=100 --no-banner --report-format json --report-path gitleaks-history.json .
cargo fmt --all -- --check
cargo clippy --locked --all-targets --all-features -- -D warnings
cargo test --locked --all-targets --all-features
bash -n install.sh
shellcheck --format=json install.sh
python3 tests/installers.py
```

Para varrer apenas o snapshot, extraia `git archive` em diretório vazio e execute `gitleaks dir` nesse diretório. Não inclua configurações operacionais ou datasets. As bases RustSec e as regras de registry evoluem: uma repetição futura pode apresentar novos alertas. Este relatório preserva o resultado e a identidade da base usados nesta data.

---

[← Dossiê de segurança](PT-BR-Seguranca-e-conformidade) · [SBOM](PT-BR-SBOM-e-componentes)
