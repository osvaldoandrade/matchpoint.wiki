# Memória e paralelismo

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Memoria-e-paralelismo) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Memory-and-parallelism) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Memoria-y-paralelismo)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Memoria-e-paralelismo) para usar o endereço com idioma.

O DAT transferido, os estágios controlados de descriptografia e o array de bits usam mapeamentos anônimos bloqueados com `mlock`. Se o sistema não permitir bloquear a memória, o carregamento falha. Não há fallback do DAT para arquivo ou memória desbloqueada.

## Ciclo de vida da referência

| Evento | Efeito |
| --- | --- |
| Novo job OAuth | Token `client_credentials` e DAT novos |
| Preload com D | Um download pendente, consumido por um único job |
| Pausa no mesmo processo | Filtro permanece associado ao mesmo job |
| Conclusão, falha ou exclusão | Referência liberada depois de juntar workers |
| Sign out ou saída normal | Filtros e chave da sessão são liberados |
| Reinício | Sem cache; retomada baixa novamente o snapshot fixado |

A última referência zera o mapeamento antes de desmontá-lo. A chave de login pode durar entre jobs até logout/mudança de perfil/saída; isso não transforma o filtro de um job em cache reutilizável para outros jobs.

## Dimensionar RAM

O limite `max_memory_mib` restringe bits residentes, inclusive jobs pausados. O pico também inclui chunks da transferência, buffer AEAD contíguo, plaintext ainda comprimido quando aplicável, bits decodificados, filas e buffers CSV/Parquet. O limite do filtro não é um teto absoluto do RSS.

Finalize ou exclua jobs pausados para liberar referências. Consulte os limites de memória bloqueada do sistema quando `mlock` for negado. Aumentar apenas o limite da aplicação não aumenta o limite do sistema operacional.

Essas garantias cobrem mapeamentos controlados pela aplicação. Buffers temporários de HTTP/TLS/codecs/criptografia não são todos bloqueados. Dumps privilegiados, hibernação e limpeza após `SIGKILL` ou perda de energia estão fora dessa garantia. Entradas, checkpoints e resultados continuam em disco.

## Limite de memória no Linux e WSL2

Confira os limites do shell que inicia a aplicação:

```sh
ulimit -Sl
ulimit -Hl
```

Os valores de Bash para memória bloqueada são expressos em KiB. O pico de mapeamentos simultâneos precisa caber no limite disponível. Se o limite hard já permitir o valor necessário, ajuste o soft no próprio terminal antes de iniciar o aplicativo. Se o hard for insuficiente, o administrador deve ajustar a política do usuário/sessão de acordo com o tamanho aprovado e iniciar uma sessão nova. Não execute o aplicativo como root para contornar a política.

O instalador não concede capabilities ao binário nem muda limites globais. A falha permanece explícita quando não é possível bloquear a referência.

## Threads de CPU

Use **New Job**, **Settings → Rules**, **T** em Jobs ou `--threads` para selecionar 1–256 workers. O padrão é CPUs disponíveis limitado a 32; metadados antigos sem threads usam 1.

```sh
pgm-data match --input events.parquet --key device_id --transform sha256 --threads 8
pgm-data job resume JOB_ID --threads 4
pgm-data job threads JOB_ID --threads 2
```

O coordenador lê registros reais em ondas de até 8.192, distribui chunks para workers persistentes e escreve os resultados em ordem. Cada fila de entrada tem capacidade 1; a fila de resultados tem capacidade N. O filtro é compartilhado por referência e não é copiado por thread.

Pausa/cancelamento junta todos os workers e confirma um checkpoint. O número de threads pode mudar entre execuções sem mudar regra ou fingerprint. Mais threads podem piorar o desempenho por custo de hashing, memória, parsing ou disco; compare com a linha de base de uma thread.

## Política de cache antigo

No primeiro lançamento desta política, o serviço remove somente arquivos de cache legados reconhecidos e grava `ram-only-v1.json`. Pare binários antigos antes dessa transição. A remoção de arquivos em SSD não equivale a apagamento forense dos setores.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
