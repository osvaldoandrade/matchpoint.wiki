# Desenvolvimento e testes

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Desenvolvimento-e-testes) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Development-and-testing) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Desarrollo-y-pruebas)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Desenvolvimento-e-testes) para usar o endereço com idioma.

O crate e os binários mantêm o namespace `pgm-data`. O produto e sua documentação usam **MatchPoint**. O código do projeto usa a [licença MIT](https://github.com/osvaldoandrade/matchpoint/blob/main/LICENSE), também declarada por `license = "MIT"` no manifesto. `publish = false` mantém desabilitada a publicação no registro de crates; isso não altera a licença. A fonte VGA de terceiros mantém sua licença CC BY-SA 4.0 e sua atribuição em `assets/fonts/`.

## Preparar o ambiente

```sh
git clone https://github.com/osvaldoandrade/matchpoint.git
cd matchpoint
cargo build --locked --bin pgm-data
cargo run --locked --bin pgm-data -- --help
```

O projeto fixa Rust 1.94.0, incluindo rustfmt e Clippy. Use `Cargo.lock`. Depois da primeira obtenção das dependências, `--offline` permite verificação com o cache local.

## Verificação antes de publicar

```sh
bash -n install.sh
python3 tests/installers.py
pwsh -NoProfile -File tests/installers.Tests.ps1
cargo fmt --all -- --check
cargo clippy --locked --all-targets --all-features -- -D warnings
cargo test --locked --all-targets --all-features
cargo build --locked --release --bin pgm-data --bin pgm-bench
```

O CI em `.github/workflows/ci.yml` executa formatação, Clippy, contratos do instalador e testes em macOS e Linux para pushes e pull requests. O job de segurança executa RustSec/Cargo Audit e Gitleaks com saída redigida. Um job Windows verifica o bootstrap PowerShell com WSL simulado; isso não comprova a instalação em um host Windows real. O build release acima é uma verificação local adicional; não substitui publicação ou assinatura de uma distribuição.

No Linux, os testes com filtros grandes exigem limite suficiente de memória bloqueada. O CI aumenta esse limite apenas no processo de testes; a instalação do usuário não altera a política do sistema. O teste PowerShell requer PowerShell disponível e não instala WSL.

## Que evidência os testes cobrem

| Área | Verificação |
| --- | --- |
| Formatos e criptografia | Vetores independentes, headers, checksums, GCM/AAD e rejeição de corrupção |
| Dados | CSV multilinha, Parquet/codec/projeção, strings, ordem, duplicatas e erros de chave |
| Rede | Fixtures HTTP locais, retries, Range, ETag, deadlines e recuperação de interrupção |
| Sessão | Login, credenciais em RAM, renovação, mudança de perfil e recusa de flags secretas |
| Jobs | Checkpoint, pausa, retomada, pin de referência, publicação e exportação sem sobrescrita |
| Memória e concorrência | Referência compartilhada, negação de mlock, workers e limpeza |
| Interface | Renderização em tamanhos diferentes, foco, formulários, ajuda e navegação |
| Instalador | Git real em fixture, atualização, ref inválida, paths com espaços, autenticação negada, checksum, falha de build, ownership, lock e PATH |
| Pacote | Instalação/uninstall restritos aos caminhos previstos |

Fixtures sintéticos e servidores de loopback não provam aceitação de um serviço real. Testes de render não substituem uma sessão no terminal nativo. Verifique cada integração e plataforma no seu contexto.

Se um sandbox impedir `bind` de loopback com `PermissionDenied`, execute os mesmos testes em um ambiente autorizado que permita servidores locais. Não remova cenários nem mude seu significado para contornar essa limitação.

## Testes e desempenho focados

```sh
cargo test --locked --test matching_outputs
cargo test --locked --test matching_auth
cargo test --locked --test resident_parallel
cargo run --locked --release --bin pgm-bench -- --rows 1000000
```

O benchmark usa dados sintéticos locais. Registre hardware, formato, número de linhas, regras, threads e tamanho do filtro para comparar resultados. Uma medição sintética não é garantia de throughput com dados reais.

## Higiene e contribuição

Datasets locais e artefatos em `test-data/`, `target/` e `dist/` não entram no Git. O diretório `tests/fixtures/` contém somente vetores pequenos sintéticos. Use Gitleaks antes de publicar alterações de credenciais, exemplos ou fixtures e revise os arquivos preparados para commit.

Mantenha a ajuda integrada e os exemplos de CLI compatíveis com o executável. Atualize este Wiki junto de mudanças de comportamento e siga [Manutenção do Wiki](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Manutencao-do-Wiki). Licenças e atribuições de terceiros continuam junto dos respectivos assets; a fonte VGA é CC BY-SA 4.0 e permanece sem modificação.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
