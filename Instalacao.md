# Instalação

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Installation) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Instalacion)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao) para usar o endereço com idioma.

Instale pelo terminal. O script prepara as ferramentas de compilação, obtém o código do projeto e instala **MatchPoint** para seu usuário. A comparação continua local.

| Sistema | Caminho |
| --- | --- |
| macOS | Bash, ferramentas Apple e compilação Rust local |
| Linux | Bash e pacotes da distribuição; Debian/Ubuntu, Fedora, Arch ou openSUSE |
| Windows | PowerShell → Ubuntu no **WSL2** → mesmo instalador Linux |

## macOS e Linux

Execute como usuário normal, em um terminal interativo:

```sh
curl --proto '=https' --tlsv1.2 -fsSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.sh | bash
```

Ao terminar, abra outro terminal e execute:

```sh
matchpoint --version
matchpoint tui
```

**Primeiro uso:** no macOS, conclua a janela de instalação das Command Line Tools da Apple e repita o comando. CMake ausente é obtido da distribuição oficial com checksum SHA-256. No Linux, o instalador usa `sudo` somente para instalar pacotes de compilação; a compilação e os executáveis pertencem ao usuário. O download inicial exige `curl` já disponível.

## Windows com WSL2

No **PowerShell**:

```powershell
curl.exe --proto '=https' --tlsv1.2 -fSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.ps1 -o install-matchpoint.ps1
if ($LASTEXITCODE -eq 0) { powershell -NoProfile -ExecutionPolicy Bypass -File .\install-matchpoint.ps1 }
```

O bootstrap verifica Ubuntu e solicita WSL2. No primeiro uso, Windows pode exigir privilégios de administrador, ativação de virtualização e reinício. Abra Ubuntu uma vez, crie seu usuário Linux normal, saia e repita o comando. As etapas de instalação e reinício seguem o [procedimento oficial da Microsoft](https://learn.microsoft.com/en-us/windows/wsl/install).

Depois, abra **Ubuntu** e use `matchpoint tui`. O aplicativo e Rust ficam dentro do Linux. Arquivos do Windows estão acessíveis em `/mnt/c`; mantenha o estado dos jobs e o clone no filesystem Linux, dentro do home, para preservar locks e semântica de arquivos. Não há `.exe` nativo neste fluxo.

Para selecionar uma distribuição já instalada:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\install-matchpoint.ps1 -Distribution Ubuntu-24.04
```

## Acesso ao código e ferramentas

O pequeno repositório [matchpoint-install](https://github.com/osvaldoandrade/matchpoint-install) distribui somente os scripts. O [código da aplicação](https://github.com/osvaldoandrade/matchpoint) é público; a clonagem padrão não exige login no GitHub.

Se o seu ambiente exigir autenticação Git, credenciais já configuradas são reutilizadas. Quando necessário, o instalador obtém GitHub CLI oficial, verifica o checksum e abre o fluxo padrão de login no navegador. O instalador não pede tokens em parâmetros. Em um terminal sem interação e com acesso restrito, configure o acesso Git antes de instalar.

Rust segue a versão exata de `rust-toolchain.toml`, atualmente **1.94.0**. Uma toolchain compatível existente é reutilizada; se necessário, o instalador usa o [rustup oficial](https://rust-lang.github.io/rustup/installation/index.html), sem trocar sua toolchain padrão. A compilação executa `cargo build --locked --release --bin pgm-data --target-dir target`.

A instalação pode demorar alguns minutos na primeira execução e precisa de rede, espaço para as dependências e memória de compilação. Configure URLs, credenciais e chave DAT na TUI conforme [Primeiros passos](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Primeiros-passos).

## Destinos e opções

| Conteúdo | Destino padrão |
| --- | --- |
| Comandos `matchpoint` e `pgm-data` | `~/.local/bin` |
| Clone gerenciado | `~/.local/share/matchpoint/source` |
| Executáveis por commit e ferramentas auxiliares | `~/.local/lib/matchpoint` |
| Registro com commit e Rust usados | `~/.local/share/matchpoint/installation.txt` |
| Configuração de PATH | `~/.local/share/matchpoint/env` |

O instalador acrescenta uma linha identificada aos perfis Bash/Zsh e preserva perfis que sejam symlinks. Ele imprime como ativar o PATH no terminal atual. Para inspecionar o script ou passar opções, baixe-o antes:

```sh
curl --proto '=https' --tlsv1.2 -fSL https://raw.githubusercontent.com/osvaldoandrade/matchpoint-install/main/install.sh -o install-matchpoint.sh
bash install-matchpoint.sh --help
bash install-matchpoint.sh --prefix "$HOME/.local" --no-path
```

| Opção | Efeito |
| --- | --- |
| `--prefix /caminho/absoluto` | Altera clone, ferramentas e destino dos comandos |
| `--ref TAG_OU_COMMIT` | Compila a referência Git escolhida; padrão `main` |
| `--skip-system-deps` | Exige ferramentas de compilação já instaladas |
| `--no-path` | Preserva perfis de shell; invoque o executável pelo caminho absoluto |

Se já existir um `pgm-data` de `make install` ou outro instalador, o novo fluxo recusa sobrescrevê-lo. Remova-o pelo mecanismo que o instalou ou selecione outro prefixo. Não use `make uninstall` para remover os symlinks deste instalador.

## Atualizar e voltar a uma versão

Repita o mesmo comando de instalação. O instalador recusa clones com alterações locais, diretórios sem marcador de ownership e comandos de outros instaladores. Uma compilação que falhe preserva o executável anterior. Versões anteriores permanecem em `lib/matchpoint/versions`.

Para voltar a um commit aprovado, execute novamente `bash install-matchpoint.sh --ref COMMIT`. O código é recompilado antes de trocar os comandos. Antes de atualizar, encerre a aplicação e preserve seus jobs.

## Falhas e diagnóstico

A última linha informa `result`, `stage` e `elapsed_seconds`. Corrija a causa indicada e execute novamente; nunca coloque senhas, tokens ou chaves nos comandos de diagnóstico.

| Situação | Ação |
| --- | --- |
| Acesso negado ao repositório | Confirme que a conta usada tem acesso e que o login GitHub foi concluído |
| Ferramentas Apple em instalação | Termine o diálogo e execute novamente |
| WSL pede reinício ou usuário | Conclua a etapa do Windows/Ubuntu e repita |
| Clone com alterações locais | Preserve o trabalho antes de atualizar; o instalador não faz reset |
| Outro instalador em execução | Aguarde; se houve encerramento forçado, confirme que não há processo ativo antes de remover o diretório vazio `lib/matchpoint/install.lock` |
| Compilação falhou | Verifique a primeira mensagem de Cargo, rede e espaço; o executável anterior permanece |
| `matchpoint` não encontrado | Abra novo terminal ou carregue o arquivo `share/matchpoint/env` impresso pelo instalador |
| DAT falha em `mlock` | Consulte [Memória e paralelismo](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Memoria-e-paralelismo); instalar o programa não altera os limites de memória do sistema |

## Onde os dados ficam

O namespace de dados permanece `pgm-data`; instalar ou atualizar não configura credenciais e não move datasets, jobs ou resultados.

| Ambiente | Diretório padrão |
| --- | --- |
| macOS | `~/Library/Application Support/pgm-data` |
| Linux e WSL2 | `$XDG_DATA_HOME/pgm-data` ou `~/.local/share/pgm-data` |
| Override explícito | Valor de `PGM_DATA_HOME` |

`PGM_DATA_HOME` relativo é resolvido a partir do processo. Para um ambiente isolado, use um caminho absoluto. `matchpoint doctor` verifica informações locais; não valida acesso ao servidor.

## Compilação manual e pacotes

O fluxo anterior continua disponível para desenvolvimento:

```sh
git clone https://github.com/osvaldoandrade/matchpoint.git
cd matchpoint
cargo build --locked --release --bin pgm-data
./target/release/pgm-data --help
```

Para `.pkg`, `.dmg` e o launcher Ghostty, consulte [Distribuição macOS](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Distribuicao-macOS) e [Interface terminal](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Interface-terminal).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
