# Instalação

O caminho de distribuição e a validação em CI usam **macOS**. O código utiliza memória Unix bloqueada; a CLI e a biblioteca contêm suporte a outros ambientes Unix, mas isso não estabelece uma distribuição Linux validada. Não há fluxo Windows documentado.

## Compilar a partir do repositório

Pré-requisitos: Git, toolchain **Rust 1.94.0** e ferramentas de compilação do sistema. O arquivo `rust-toolchain.toml` fixa a versão e inclui `rustfmt` e `clippy`.

```sh
git clone https://github.com/osvaldoandrade/matchpoint.git
cd matchpoint
cargo build --locked --release --bin pgm-data
./target/release/pgm-data --version
./target/release/pgm-data --help
```

O repositório é privado: use uma conta com acesso. O nome da pasta clonada não altera os nomes `pgm-data` do binário, do crate e do armazenamento.

## Instalação para o usuário

```sh
make install
```

O destino padrão é `~/.local/bin/pgm-data`, sem `sudo`. Garanta que `~/.local/bin` esteja no seu `PATH`. `PREFIX` permite selecionar outro diretório de instalação:

```sh
make install PREFIX="$HOME/.local"
pgm-data --version
pgm-data tui
```

`make uninstall` remove o binário instalado por esse fluxo. Os dados do aplicativo ficam em diretório separado e são preservados.

## Terminal recomendado

Use um terminal com cores ANSI e suporte Unicode. A interface se adapta a terminais compactos; uma janela mais larga deixa os detalhes de jobs e a navegação do manual mais confortáveis.

Para usar o perfil e a fonte fornecidos com o projeto no Ghostty:

```sh
packaging/ghostty/run-ansi.command
```

O launcher compila o binário de desenvolvimento com dependências já disponíveis localmente (`--offline`), instala a fonte para o usuário e abre o Ghostty com o diretório do projeto como diretório de trabalho. Faça uma compilação normal antes se o cache de dependências estiver vazio. Veja [Interface e aparência](https://github.com/osvaldoandrade/matchpoint/wiki/Interface-terminal).

## Onde os dados ficam

| Ambiente | Diretório padrão |
| --- | --- |
| macOS | `~/Library/Application Support/pgm-data` |
| Outros ambientes Unix | `$XDG_DATA_HOME/pgm-data` ou `~/.local/share/pgm-data` |
| Override explícito | Valor de `PGM_DATA_HOME` |

Um `PGM_DATA_HOME` relativo é resolvido a partir do diretório do processo. Use um caminho absoluto para ambientes isolados.

```sh
PGM_DATA_HOME=/tmp/matchpoint-sandbox pgm-data doctor
```

`doctor` verifica informações locais; não valida credenciais nem disponibilidade do servidor. Para pacotes `.pkg` e `.dmg`, consulte [Distribuição macOS](https://github.com/osvaldoandrade/matchpoint/wiki/Distribuicao-macOS).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/Glossario-e-FAQ)
