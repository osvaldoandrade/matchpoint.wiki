# Distribuição, autenticidade e atualização

O instalador atual **compila o MatchPoint a partir do código-fonte e das versões bloqueadas no Cargo.lock**. Ele não baixa um binário MatchPoint assinado e não verifica uma assinatura de autoria antes de instalar. Essa distinção integra a avaliação do commit `0399be3e3e33b613cbe89ddc4978a953463928ca`, em 23/10/2026 UTC.

## Controles existentes e seus limites

| Mecanismo verificado | O que comprova ou controla | Limite |
| --- | --- | --- |
| Bootstrap baixado por HTTPS, `curl --proto '=https' --tlsv1.2` | Canal HTTPS para os downloads feitos pelo helper | Script remoto em branch mutável não tem assinatura obrigatoriamente verificada |
| Fonte em `osvaldoandrade/matchpoint`, fetch de `--ref`, checkout detached | Identidade exata do commit usado | O padrão é `main`; o instalador não executa `git verify-commit` nem valida identidade de signatário |
| `cargo build --locked --release --bin pgm-data` e toolchain exata | Resolução de versões travada e compilação local | Não prova build bit a bit reproduzível em sistemas diferentes nem autoria do resultado |
| Checksums SHA-256 de crates no Cargo.lock | Identidade/integridade dos pacotes do registry verificada pelo Cargo | Não equivale a auditoria do conteúdo ou assinatura do fornecedor |
| Checksums das ferramentas GitHub CLI/CMake | Compara download com lista publicada pelo mesmo canal | Não há raiz de confiança independente ou assinatura obrigatória dessa lista |
| `installation.txt` com commit e Rust; versões em `lib/matchpoint/versions/<commit>` | Rastreabilidade da instalação e preservação de versões | O manifesto local não é assinado; o usuário/administrador pode modificá-lo |
| GitHub marcou o commit avaliado como `verified: true` na consulta | Metadado de verificação da assinatura do commit no GitHub | O instalador não exige esse estado; isso não assina o binário local |
| Anexos desta Wiki com SHA-256 | Detecção de alteração comparada a uma cópia confiável da lista | A lista é sem assinatura; não é uma atestação SLSA ou certificação |

Fontes: [instalador avaliado](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/install.sh), [commit e verificação](https://github.com/osvaldoandrade/matchpoint/commit/0399be3e3e33b613cbe89ddc4978a953463928ca), [Cargo.lock](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/Cargo.lock), [metadados de verificação coletados](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/verification.json). O [Cargo Book](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html) explica o papel das versões exatas no lockfile.

Na consulta desta avaliação, a coleção de GitHub Releases do projeto estava vazia. Não foi encontrada, no fluxo de instalação examinado, distribuição de binário final com assinatura, manifesto assinado, SBOM assinado ou proveniência de build verificada pelo cliente. O bootstrap público no commit `fa1be9c4016bf8a09fcdc75d7a26f6852b102541` é uma origem separada e deve ter sua revisão registrada junto da revisão da aplicação.

<a id="processo-de-atualizacao"></a>

## Processo de atualização

O cliente não tem atualizador automático. O procedimento operacional documentado para uma atualização é:

1. **Mantenedor:** identificar o commit candidato e o motivo; executar testes, lint, SCA/SAST e secret scanning; gerar novo SBOM e registrar diferenças relevantes. Uma análise antiga não cobre dependências ou código novos.
2. **Implantador:** avaliar os resultados e aprovar um SHA completo para seu ambiente. Registrar também o SHA do instalador revisado, toolchain e sistemas suportados. Evitar implantação baseada apenas em `main`.
3. **Operador:** pausar jobs, encerrar processos, preservar o caminho do binário anterior e os artefatos permitidos pela política de retenção. Verificar compatibilidade de configuração/checkpoint antes de reutilizar jobs.
4. Executar a cópia revisada do instalador com `--ref <SHA-aprovado>`. O instalador recusa checkout gerenciado com alterações locais, compila antes de ativar e mantém as versões em diretórios separados.
5. Validar `matchpoint --version`, `matchpoint doctor`, identidade em `installation.txt` e um job sintético. Registrar hash do executável instalado e os resultados de aceitação. A versão Cargo `0.1.0` sozinha não distingue os commits.
6. Em falha, interromper o uso do candidato e selecionar/reinstalar o commit anterior aprovado. Manter o binário anterior preservado permite recuperação mesmo sem novo build. Não reabrir checkpoints de formato incompatível; validar compatibilidade ou restaurar uma cópia aprovada dos dados de trabalho.

O código não implementa rollback transacional completo dos links de instalação nem migração reversível de todo estado entre versões. O procedimento de recuperação deve ser ensaiado no ambiente de homologação antes de depender dele. Esta publicação documental não realizou uma atualização ou rollback da instalação produtiva.

## Tratamento de vulnerabilidades

O CI atual roda Cargo Audit 0.22.2 e Gitleaks em push e pull request, além de testes e Clippy. Não há `schedule` no workflow avaliado. SAST Semgrep e SBOM deste dossiê foram gerados nesta avaliação e **não foram adicionados como jobs automáticos**. [Workflow](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/.github/workflows/ci.yml).

Para cada vulnerabilidade recebida, o mantenedor deve registrar componente/versão/commit afetado, origem do alerta, condição de exploração, impacto e decisão. A triagem distingue vulnerabilidade confirmada, recomendação de endurecimento, falso positivo e evidência insuficiente; não deve remover alertas apenas para obter um resultado verde.

A correção deve usar branch e revisão, atualizar o lockfile quando necessário, incluir verificação que reproduza o problema, repetir os scanners e identificar a primeira revisão corrigida. A comunicação ao implantador deve trazer versões afetadas, mitigação temporária, versão corrigida e instrução de atualização. O responsável pela implantação decide suspensão, mitigação ou aceite formal do risco até a correção.

O projeto não apresenta neste código um SLA contratual de correção, um SOC operante ou um calendário automático de monitoramento. A organização deve pactuar canal restrito para divulgação de falhas, responsáveis e prazos; não publique segredos ou detalhes de exploração de um ambiente real em páginas abertas. Esta Wiki documenta o processo, sem inventar histórico de operação ou certificação.

## Pendências rastreáveis desta avaliação

| ID | Ação | Responsável proposto | Evidência de encerramento |
| --- | --- | --- | --- |
| SEC-01 | Fixar Actions por SHA e imagem por digest | Mantenedor | Diff revisado e CI aprovado; [orientação oficial GitHub](https://docs.github.com/en/actions/reference/security/secure-use#using-third-party-actions) |
| SEC-02 | Definir assinatura/proveniência e verificação obrigatória do artefato instalado | Mantenedor + segurança da implantação | Testes que rejeitem artefato adulterado, não assinado e assinado por identidade não autorizada |
| SEC-03 | Automatizar reavaliação periódica e SBOM por revisão distribuída | Mantenedor | Workflow/agendamento e histórico de execuções; sem confundir com os anexos pontuais desta revisão |
| SEC-04 | Definir retenção, descarte, backup e criptografia do host | Implantador/responsável pelos dados | Política aprovada e evidência da configuração local |
| API-01 | Obter pentest, FQDNs e evidência TLS da API | Proprietário da API | Relatório/sumário compartilhável e matriz do ambiente preenchida |

Os IDs acima são registros desta Wiki, não tickets externos abertos nem compromissos de prazo já acordados. Permanecem pendentes até que a evidência de encerramento seja ligada ao registro.

---

[← Dossiê de segurança](PT-BR-Seguranca-e-conformidade) · [Instalação](PT-BR-Instalacao)
