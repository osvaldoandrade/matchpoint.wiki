# Armazenamento, retenção, descarte e logs

O MatchPoint mantém os arquivos de trabalho no disco local e a referência operacional em memória. **Não há prazo automático de retenção nem criptografia de arquivos de entrada e resultado pela aplicação.** O operador administra os originais e as exportações; o responsável pela implantação define retenção, backup, criptografia do volume e acesso ao host. Evidência: commit `0399be3e3e33b613cbe89ddc4978a953463928ca`, revisado em 23/10/2026 UTC.

## Diretórios e conteúdo

A raiz padrão é `~/Library/Application Support/pgm-data` no macOS e `$XDG_DATA_HOME/pgm-data` ou `~/.local/share/pgm-data` no Linux/WSL. `PGM_DATA_HOME` permite escolher outra raiz. Os arquivos de matching ficam em `<raiz>/matching`. Não use uma pasta sincronizada ou um compartilhamento se a implantação exigir permanência exclusiva na estação. [Resolução da raiz](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/error.rs#L156).

| Classe | Local/conteúdo | Retenção e descarte implementados |
| --- | --- | --- |
| Entrada original CSV/Parquet | Caminho selecionado pelo operador; permanece com as permissões de origem | MatchPoint não apaga nem altera o original. Retenção externa ao aplicativo. |
| Cópia da entrada do job | `matching/jobs/<UUID>/input.csv`; cópia integral, **inclusive colunas que não são a chave** | Persiste até excluir o job. O nome interno é `input.csv` mesmo quando os bytes são Parquet; a leitura reconhece o formato. |
| Referência operacional DAT e chave AES | Mapeamentos anônimos bloqueados em RAM; sem cache novo de DAT em disco | Referência pode permanecer em job pausado ou preload na sessão. É liberada ao finalizar, excluir ou encerrar a sessão, conforme as referências em memória. Drop normal zera os mapeamentos. |
| DAT local de produtor/inspeção | Arquivo escolhido em `bloom build` / `bloom inspect` | É um arquivo local explícito, fora da política de download em RAM. O produtor/operador controla retenção e descarte. |
| Metadados/checkpoint | `matching/jobs/<UUID>/job.json`: hashes, regra, contadores, posição, nome da entrada, caminho de saída e estado | Persiste até excluir o job; não contém a referência completa, token ou chave. Nome/caminho de arquivo pode ser sensível. |
| Resultado parcial | `matching/jobs/<UUID>/result.partial`, com identificadores e respostas já processadas | Mantido para retomada; publicado ao concluir ou removido com o job. |
| Resultado principal/exportações | Destino escolhido; por padrão `result-<UUID>.txt` no diretório de execução | Persiste após excluir o job. O operador precisa remover cada resultado externo e suas cópias/backups. Jobs antigos/internos podem usar `result.txt` dentro do diretório do job. |
| Settings | `matching/settings.json`: URLs, client ID, escopo, regras, limites e campos multipart | Persiste até alteração ou remoção explícita. Não armazena tokens/chave; campos multipart são texto e não devem receber segredos. |
| Logs | `matching/events.log`: eventos operacionais em append | Sem rotação ou expurgo automático. Excluir job não remove o log global. |
| Estado da interface | `session.json`, `repl-history.txt` na raiz, quando usados | Preferências e comandos persistem independentemente de jobs; caminhos e nomes podem revelar contexto. A filtragem de comandos sensíveis não substitui revisão. |
| Credenciais CLI persistidas | Keychain macOS, serviço `pgm-data`, contas vinculadas ao perfil | Permanecem até substituição/exclusão no cofre. Sair da TUI ou excluir um job não remove essas entradas. No Linux/WSL esse backend persistente não está implementado. |
| Exclusão interrompida | `matching/deleting/<UUID>-<UUID>` e locks em `matching/locks` | Exclusão renomeia o job antes de remover; a inicialização conclui exclusões pendentes válidas. Locks e log não são um dataset descartado. |
| Cache histórico | `matching/filters`, antigo `current.json`, marcador `ram-only-v1.json` | Migração remove somente entradas reconhecidas como cache legado; não apaga arquivos arbitrários nem garante sobrescrita física. |

Fontes: [importação, checkpoint e resultado](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/jobs.rs), [exclusão](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/deletion.rs), [referência residente](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/source.rs), [memória bloqueada](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/memory.rs), [estado da interface](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/tui/session.rs).

## Permissões, memória e limites

No Unix, os diretórios de matching recebem `0700` e os arquivos controlados recebem `0600`. Temporários de exportação e de produção de DAT usam criação exclusiva privada desde o `open`, correção presente no commit avaliado. Outros arquivos internos aplicam permissão após a criação dentro dos diretórios privados. Não se deve generalizar a criação atômica privada a todos os arquivos. [Criação privada](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/disk.rs#L99) · [Diretórios](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/mod.rs#L144).

O bloqueio de páginas do DAT/chave falha se o sistema não conceder memória bloqueada, sem fallback deliberado para arquivo/swap nesses mapeamentos. Isso **não** significa que todos os buffers de HTTP, JSON, credenciais, dataset ou bibliotecas estejam bloqueados ou zerados. `Secret` zera seu próprio buffer no descarte; cópias temporárias de serialização não recebem essa garantia universal. Core dumps, hibernação, snapshots, administradores e depuradores exigem controles do host. Não há isolamento SGX atestado nesta versão.

`remove_file`/`remove_dir_all` removem entradas do sistema de arquivos. Não garantem sobrescrita em SSD, ausência de cópia em snapshot ou eliminação de backup. O descarte físico/criptográfico deve seguir o mecanismo aprovado para o volume e seu ciclo de chaves.

## Procedimento operacional de retenção e descarte

1. Antes de importar, o responsável pelos dados registra finalidade, local autorizado, prazo e responsável pela remoção de **originais, cópias de jobs, resultados, logs e backups**. A aplicação não define um número de dias.
2. Execute na conta de usuário autorizada, em volume local com criptografia e acesso restrito. Evite nomes de arquivo contendo identificadores pessoais e pastas sincronizadas.
3. Ao encerrar a finalidade, pause/conclua o job e use **Jobs → Excluir** ou `matchpoint job delete <UUID> --yes`. Confirme que escolheu o job correto; esse comando remove sua cópia de entrada, metadados e parcial.
4. Remova separadamente o original, o resultado principal, as exportações e os DATs de produtor conforme o registro de retenção. Confira caminhos de saída antes de excluir; a exclusão de job deliberadamente os preserva.
5. Encerre a sessão/processo. Remova credenciais persistidas no Keychain quando não forem mais necessárias e solicite ao provedor a revogação quando aplicável.
6. Para rotacionar/expurgar `events.log`, pare os processos que mantêm o arquivo aberto e aplique a política do host, incluindo arquivos arquivados. Não há comando nativo de rotação automática.
7. Registre a execução e o tratamento de snapshots/backups. Uma listagem sem arquivo não comprova descarte físico de todas as cópias.

Este é um procedimento documentado para a operação; não é um agendamento já configurado na máquina da organização.

<a id="logs-e-controles-de-exposicao"></a>

## Logs e controles de exposição

O executável grava `matching/events.log` com `tracing`, filtro fixo `warn,pgm_data=info`, sem ANSI. Os eventos próprios de matching usam campos como fase, tamanho, quantidade de linhas, positivos/negativos, duração, tentativas, status HTTP e expiração do token. Eles não registram linhas de CSV/Parquet, conteúdo de DAT, chave AES, valores de tokens ou corpo de autenticação. Os valores de ETag não são registrados nesses eventos; sua presença pode ser registrada. [Inicialização do logger](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/main.rs#L37) · [Eventos de autenticação](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/auth.rs#L296) · [Eventos de download](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/download.rs#L113).

`Secret` implementa `Debug` com conteúdo oculto e zera seu buffer ao sair de escopo. O header Bearer recebe a marca `sensitive`. A API de token retorna erros resumidos, sem copiar o corpo para a mensagem. Os segredos entram por prompt oculto ou campos mascarados; o parser rejeita parâmetros de segredo em argumentos. [Tipo Secret](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/error.rs#L119) · [Bearer](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/auth.rs#L358) · [Parser CLI](https://github.com/osvaldoandrade/matchpoint/blob/0399be3e3e33b613cbe89ddc4978a953463928ca/src/matching/cli.rs#L223).

**Limite:** o logger não instala um filtro geral de dados pessoais. A existência de `redact_line` no código não autoriza afirmar que qualquer mensagem passa por ele. Contadores podem revelar informação comercial, e mensagens de terminal, metadados, histórico ou erros de arquivos podem conter nomes/caminhos. Coletores externos de stdout/stderr e gravações de sessão precisam de política própria. Não habilite registro de corpos HTTP nem encaminhe logs brutos como prova sem revisão.

---

[← Dossiê de segurança](PT-BR-Seguranca-e-conformidade) · [Autenticação](PT-BR-Autenticacao-e-segredos)
