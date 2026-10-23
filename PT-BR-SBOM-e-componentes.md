# SBOM e componentes de terceiros

O inventário desta revisão corresponde ao commit **`0399be3e3e33b613cbe89ddc4978a953463928ca`**, pacote `pgm-data` 0.1.0. O SBOM usa **CycloneDX 1.6**, com 396 componentes: **392 crates externos**, três bibliotecas nativas identificadas dentro de crates e uma fonte. O aplicativo é o componente raiz separado. As bibliotecas nativas não são três downloads adicionais; fazem parte do conteúdo dos respectivos pacotes.

## Downloads

- [SBOM CycloneDX JSON](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/matchpoint-source.cdx.json)
- [Inventário completo de crates — CSV, 392 linhas](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/cargo-components.csv)
- [Gerador reproduzível — Python 3.11+](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/generate_inventory.py)
- [SHA-256 dos anexos](https://raw.githubusercontent.com/wiki/osvaldoandrade/matchpoint/security-evidence/2026-10-22/SHA256SUMS)

O CSV registra nome, versão exata, relação direta/transitiva, licença declarada no pacote, SHA-256 do arquivo `.crate`, PURL e registry. O JSON acrescenta o grafo de dependências e os componentes adicionais. O hash de crate vem do Cargo.lock; não é hash do binário instalado.

## Cobertura e limites

A geração usa `cargo metadata --locked --format-version 1` e o Cargo.lock completo: inclui dependências de runtime, build, desenvolvimento e específicas de plataforma. **Não representa somente o que foi linkado em um executável macOS ou Linux.** O pacote local mais os 392 crates explicam as 393 entradas reportadas pelo Cargo Audit.

As licenças dos crates são declarações dos manifests, não parecer de compatibilidade jurídica ou prova de cumprimento de todos os notices. Todos os 392 crates têm campo de licença declarado nos metadados desta revisão. Os subcomponentes internos de bibliotecas nativas não foram expandidos recursivamente; o hash do pacote que os contém identifica os bytes distribuídos por esse pacote.

Este é um **SBOM de fonte**, sem assinatura digital e sem atestação de composição de um binário distribuído. Sistema operacional, trust store, compilador do sistema, SDK, proxy, servidor da API e dependências de um host específico ficam fora desse JSON. Esses componentes precisam do inventário da implantação.

## Dependências diretas

O projeto declara 25 dependências diretas de runtime e uma de desenvolvimento. A tabela abaixo é derivada dos manifests resolvidos; a relação completa de transitivas está no CSV.

| Pacote | Versão | Uso declarado | Licença declarada |
| --- | --- | --- | --- |
| arrow-array | 59.3.0 | Runtime | Apache-2.0 AND MIT |
| arrow-schema | 59.3.0 | Runtime | Apache-2.0 |
| aws-lc-rs | 1.18.2 | Runtime | ISC AND (Apache-2.0 OR ISC) |
| base64 | 0.23.1 | Runtime | MIT OR Apache-2.0 |
| clap | 4.6.7 | Runtime | MIT OR Apache-2.0 |
| crossterm | 0.29.0 | Runtime | MIT |
| csv | 1.4.0 | Runtime | Unlicense/MIT |
| flate2 | 1.1.10 | Runtime | MIT OR Apache-2.0 |
| futures-util | 0.3.34 | Runtime | MIT OR Apache-2.0 |
| memmap2 | 0.9.11 | Runtime | MIT OR Apache-2.0 |
| nix | 0.31.3 | Runtime | MIT |
| parquet | 59.3.0 | Runtime | Apache-2.0 |
| ratatui | 0.30.2 | Runtime | MIT |
| reqwest | 0.13.5 | Runtime | MIT OR Apache-2.0 |
| rusqlite | 0.40.2 | Runtime | MIT |
| security-framework | 3.7.0 | Runtime (macOS) | MIT OR Apache-2.0 |
| serde | 1.0.229 | Runtime | MIT OR Apache-2.0 |
| serde_json | 1.0.154 | Runtime | MIT OR Apache-2.0 |
| sha2 | 0.11.1 | Runtime | MIT OR Apache-2.0 |
| tempfile | 3.27.0 | Desenvolvimento | MIT OR Apache-2.0 |
| thiserror | 2.0.21 | Runtime | MIT OR Apache-2.0 |
| tokio | 1.53.3 | Runtime | MIT |
| tracing | 0.1.44 | Runtime | MIT |
| tracing-subscriber | 0.3.23 | Runtime | MIT |
| uuid | 1.28.0 | Runtime | Apache-2.0 OR MIT |
| zeroize | 1.9.1 | Runtime | Apache-2.0 OR MIT |

## Componentes nativos e ativo incorporado

| Componente | Versão/identidade observada | Origem e escopo |
| --- | --- | --- |
| AWS-LC | 5.11.0 | Incorporado por `aws-lc-sys` 0.46.0; versão em `aws-lc/include/openssl/base.h`. Licenças/notices próprios no pacote; não foi feita auditoria independente de todas as fontes C/assembly. |
| SQLite | 3.53.2 | `libsqlite3-sys` 0.38.2, feature `bundled`; versão em `sqlite3/sqlite3.h`. A biblioteca legada de jobs usa SQLite; presença no grafo não significa serviço SQL externo no matching. |
| Zstandard | 1.5.7 | `zstd-sys` 2.1.1+zstd.1.5.7; decodificação de dados comprimidos. |
| PxPlus IBM VGA 8x16 | Arquivo do Font Pack 2.2, SHA-256 no SBOM | Fonte de VileR, CC BY-SA 4.0; [atribuição e licença](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/assets/fonts/ATTRIBUTION.md). |

Arrow/Parquet, Brotli, Flate2/Miniz, Rustls, Reqwest, bibliotecas de interface, criptografia e suporte de plataforma estão no inventário Cargo. O código do MatchPoint é MIT; isso não muda as licenças dos componentes de terceiros.

## Ferramentas de instalação e CI

| Componente externo ao runtime inventariado | Referência observada | Onde atua |
| --- | --- | --- |
| Rust/Cargo | 1.94.0 | Toolchain fixada no repositório |
| CMake opcional do instalador | 4.4.4 | Download auxiliar quando necessário no macOS; ferramenta já disponível no host pode ter outra versão |
| GitHub CLI opcional | 2.102.1 | Preparação de acesso ao código quando necessário |
| Cargo Audit no CI | 0.22.2 | Varredura de dependências |
| Gitleaks no CI | `ghcr.io/gitleaks/gitleaks:v8.30.1` | Varredura de segredos; tag sem digest |
| Actions de checkout e Rust | `actions/checkout@v4`, `dtolnay/rust-toolchain@1.94.0` | Referências mutáveis; registradas como endurecimento pendente |
| Git, curl, compiladores, make, Perl, SDK e gerenciador de pacotes | Dependentes do host | Inventariar na imagem/estação usada para o build |

Essa tabela não afirma que as ferramentas estejam incorporadas ao executável. [Instalador](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/install.sh) · [CI](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/.github/workflows/ci.yml).

## Gerar novamente

Em um checkout limpo do SHA avaliado, com Cargo e Python 3.11+:

```sh
cargo metadata --locked --format-version 1 > metadata.json
python3 generate_inventory.py --source . --metadata metadata.json --output evidence
```

Use a cópia do gerador anexada nesta Wiki. Ele não lê configurações operacionais, credenciais ou datasets. O horário do SBOM muda em nova execução; `--timestamp` permite reproduzir o horário registrado. Para outro commit, gere outro inventário e revise os componentes nativos: caminhos e formatos de metadados podem mudar.

O JSON desta entrega foi validado contra o [schema oficial CycloneDX 1.6](https://raw.githubusercontent.com/CycloneDX/specification/1.6/schema/bom-1.6.schema.json), além da correspondência entre lockfile, CSV, componentes e referências do grafo. Consulte o [relatório de segurança](PT-BR-Relatorio-de-seguranca-2026-10-22) para o resultado SCA; possuir um SBOM não significa aprovação de segurança.

---

[← Dossiê de segurança](PT-BR-Seguranca-e-conformidade) · [Distribuição](PT-BR-Distribuicao-e-atualizacoes-seguras)
