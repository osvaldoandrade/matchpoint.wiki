# Jobs, pausa e recuperação

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Jobs-and-recovery) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Jobs-y-recuperacion)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao) para usar o endereço com idioma.

Um job é a unidade durável de trabalho: UUID, cópia da entrada, regras, fingerprint do filtro, destino primário, contadores e checkpoint. Retome essa unidade em vez de recriá-la a cada falha.

## Estados e retomada

| Estado | Significado operacional |
| --- | --- |
| `PREPARED` | Entrada preparada; pode aguardar download ou primeira execução |
| `RUNNING` | Matching foi iniciado; após interrupção, requer retomada e validação |
| `PAUSED` | Parada coordenada com checkpoint confirmado |
| `PREPARE_FAILED` | Falha local de processamento registrada; corrigir causa e retomar |
| `COMPLETED` | Resultado final publicado; consultas posteriores verificam integridade |

Falhas de download ou validação anteriores ao processamento podem deixar o job no estado já salvo. Por isso, considere também a fase de atividade e a mensagem de erro; o nome do estado isolado não identifica todas as causas.

```mermaid
flowchart LR
    A[Preparar entrada] --> B[PREPARED]
    B --> C[Obter e validar DAT]
    C --> D[RUNNING]
    D --> E[PAUSED]
    E --> C
    D --> F[COMPLETED]
    D --> G[PREPARE_FAILED]
    G --> C
```

## Pausar e retomar

Na TUI, **P** solicita parada segura e **R** retoma o selecionado depois que o worker parar. Na CLI, **Ctrl+C** solicita cancelamento coordenado.

```sh
pgm-data job list
pgm-data job status JOB_ID
pgm-data job resume JOB_ID --threads 4
```

Checkpoints são confirmados a cada 100.000 registros por padrão e ao pausar. Eles preservam posição de CSV ou offset de linhas Parquet, contadores e SHA-256 do prefixo de saída. Uma retomada elimina bytes ainda não confirmados antes de continuar.

**No mesmo processo**, um job pausado mantém seu filtro em RAM. **Depois de sair**, é necessário obter token/DAT novamente e reproduzir o fingerprint do filtro original. Não há cache DAT em disco para retomada offline. Se o servidor só oferecer um snapshot novo, restaure o snapshot exato ou crie outro job.

## Falha durante o download

Se a entrada já foi preparada, o UUID permanece em Jobs: corrija fonte, autenticação ou rede e pressione **R**. Falhas anteriores à preparação devolvem o formulário New Job para correção. Leia [Downloads e retries](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Downloads-e-retries) antes de alterar limites.

## Exclusão

Na TUI, **X/Delete** abre confirmação com Cancel selecionado. Pela CLI:

```sh
pgm-data job delete JOB_ID --yes
```

Remove apenas a cópia de entrada, metadados, checkpoint e saídas internas daquele job, liberando o filtro pausado. Preserva o dataset original, o resultado primário externo e as exportações. A remoção do estado é irreversível sem backup próprio.

Jobs em uso ficam protegidos por locks estáveis. Se a exclusão for interrompida depois de colocar o diretório em estágio, o próximo lançamento tenta concluir apenas estágios reconhecidos em `matching/deleting/`. Não edite UUIDs ou siga links simbólicos para forçar limpeza.

## Backup

Pause ou encerre o aplicativo, copie seu diretório de dados como unidade consistente e copie separadamente os resultados externos. Não conte com o backup de jobs para guardar DAT ou chave AES: esses valores não são persistidos. Preserve a capacidade de obter o snapshot exato no provedor.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
