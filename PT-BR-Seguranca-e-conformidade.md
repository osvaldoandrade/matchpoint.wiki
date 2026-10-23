# Segurança e evidências para implantação

Esta página reúne as respostas de segurança do **MatchPoint 0.1.0, commit `0399be3e3e33b613cbe89ddc4978a953463928ca`**, avaliadas em **22/10/2026, horário de Brasília**. A execução dos scanners terminou em 23/10/2026 UTC. O mantenedor fornece as evidências do cliente; o proprietário da API fornece as evidências do serviço; a organização que implanta decide o aceite do ambiente.

**Resultado:** SCA sem vulnerabilidades conhecidas ou avisos na base consultada; varredura de segredos sem achados; 256 testes Rust e 19 testes do instalador aprovados. A análise estática identificou recomendações de endurecimento do CI. **Pentest da API, FQDNs do ambiente e autenticidade verificável do binário final permanecem pendentes de evidência ou implementação.** Este dossiê não declara aprovação de produção.

## Respostas ao questionário

| Item solicitado | Resposta e situação | Evidência |
| --- | --- | --- |
| 1. Relatório recente de vulnerabilidades, SAST e SCA | **Disponível.** Cargo Audit/RustSec, Semgrep, Gitleaks, Clippy e ShellCheck; resultados, alertas triados, versões e limites registrados. | [Relatório de 22/10/2026](PT-BR-Relatorio-de-seguranca-2026-10-22) |
| 2. Pentest ou avaliação da API de referência | **Não fornecido.** A API é um serviço externo ao código deste cliente. Os testes locais usam servidores sintéticos e não constituem pentest do provedor. | [Evidências necessárias da API](PT-BR-Evidencias-da-API-de-referencia) |
| 3. SBOM/componentes de terceiros | **Disponível.** CycloneDX 1.6: 392 crates externos, três bibliotecas nativas identificadas e uma fonte; o aplicativo aparece como componente raiz. CSV contém todas as dependências Cargo, com versões, licenças declaradas, PURLs e hashes. | [SBOM e componentes](PT-BR-SBOM-e-componentes) |
| 4. Autenticação, armazenamento, expiração e rotação | **Documentado.** Grants com JSON, Bearer, access token em RAM, sessão interativa sem persistência de segredos e Keychain para persistência explícita no macOS. Rotação do client secret e revogação pertencem ao provedor. | [Autenticação e segredos](PT-BR-Autenticacao-e-segredos) |
| 5. URLs/FQDNs, protocolos e portas | **Parcial.** O cliente usa os destinos `token_url` e `dat_url`, configurados por implantação, via HTTPS/TCP, normalmente 443. O repositório não define FQDNs de produção. Instalação e execução têm necessidades distintas. | [Matriz de rede](PT-BR-Rede-e-fluxo-de-dados) |
| 6. TLS 1.2 ou superior | **Confirmado no cliente avaliado.** Reqwest 0.13.5 usa Rustls 0.23.46 com TLS 1.2/1.3 e validação de certificado/hostname. **A negociação e a política do servidor real não foram medidas.** HTTP só é permitido em loopback com opção explícita de teste. | [TLS e limites da confirmação](PT-BR-Rede-e-fluxo-de-dados#tls-12-ou-superior) |
| 7. CSV/Parquet não enviados a serviços externos | **Confirmado por revisão do fluxo de matching do executável avaliado.** A aplicação copia e compara os registros localmente; não faz upload do dataset, do resultado ou de identificadores por linha. Autenticação e download da referência são chamadas externas. | [Fluxo de dados e escopo](PT-BR-Rede-e-fluxo-de-dados#quais-dados-saem-da-maquina) |
| 8. Armazenamento, retenção e descarte | **Documentado.** Entrada original, cópia de job, referência em RAM, resultados, checkpoints e logs têm destinos e ciclos distintos. Não há TTL automático nem criptografia de entrada/resultado pela aplicação. | [Ciclo de vida dos dados](PT-BR-Ciclo-de-vida-dos-dados) |
| 9. Proteção dos logs | **Controles identificados.** Eventos próprios registram fases, contagens, códigos e duração; não incluem corpos HTTP, tokens, chaves ou linhas do dataset. `Secret::Debug` oculta valores. Não existe um sanitizador universal instalado no logger. | [Logs e controles](PT-BR-Ciclo-de-vida-dos-dados#logs-e-controles-de-exposicao) |
| 10. Integridade/autenticidade de instalação | **Integridade parcial; assinatura do binário ausente.** HTTPS, identidade do commit, `Cargo.lock`, compilação `--locked` e checksums de ferramentas auxiliares. O instalador não exige assinatura do commit, manifest assinado ou assinatura do binário. | [Distribuição e autenticidade](PT-BR-Distribuicao-e-atualizacoes-seguras) |
| 11. Atualização e tratamento de vulnerabilidades | **Documentado.** Atualização manual por commit, verificações antes da ativação e procedimento de triagem/correção/revalidação. O CI atual executa Cargo Audit e Gitleaks em push/PR; não há atualização automática do cliente nem varredura periódica configurada nesse workflow. | [Processo de atualização](PT-BR-Distribuicao-e-atualizacoes-seguras#processo-de-atualizacao) |
| Diagrama de arquitetura e fluxo | **Disponível.** Fronteira da estação, armazenamento, segredos, token, DAT e distribuição separados, com sequência das chamadas. | [Diagramas](PT-BR-Rede-e-fluxo-de-dados#arquitetura-e-fronteiras) |

## Como interpretar estas evidências

As conclusões se aplicam ao commit citado, aos comandos executados e ao fluxo público de CLI/TUI. O código também contém biblioteca legada de processamento HTTP por registro; ela não é o caminho do executável principal. Quem incorporar essa biblioteca ou modificar o cliente precisa reavaliar a afirmação de processamento local.

O SBOM descreve fontes e dependências resolvidas, incluindo alvos e dependências de desenvolvimento. Ele não atesta a composição de um binário instalado, a segurança da API, o host do cliente ou todos os subcomponentes internos de código nativo incorporado. Os relatórios não incluem credenciais, configurações privadas nem dados reais.

**Critério editorial desta publicação:** cada afirmação descreve um controle existente, uma medição ou uma lacuna. A Wiki concentra a documentação por decisão do projeto; esta entrega não muda código, contratos, retenção, credenciais ou CI. Uma correção documental pode ser revertida pelo histórico da Wiki. A aceitação de risco e a implantação não decorrem da publicação.

## Texto para encaminhar com os links

> Disponibilizamos na Wiki do MatchPoint o dossiê de segurança da versão analisada, incluindo relatório SAST/SCA, varredura de segredos, SBOM, autenticação, rede, TLS, ciclo de vida dos dados, instalação, atualização e diagramas. O matching do executável avaliado processa CSV/Parquet localmente, sem envio de registros à API; as integrações externas tratam autenticação e obtenção da referência. O dossiê registra separadamente as evidências que dependem do proprietário da API e os controles de distribuição ainda não implementados, para que a avaliação considere o comportamento demonstrado da solução.

---

[← Central de documentação](PT-BR-Home) · [Arquitetura](PT-BR-Arquitetura) · [Relatório](PT-BR-Relatorio-de-seguranca-2026-10-22)
