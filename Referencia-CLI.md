# Referência da CLI

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Referencia-CLI) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-CLI-reference) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Referencia-CLI)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Referencia-CLI) para usar o endereço com idioma.

O executável é `pgm-data`. Cada comando aceita `--help`; `-h` mostra ajuda curta e `--help` inclui os exemplos disponíveis.

## Comandos principais

| Comando | Resultado |
| --- | --- |
| `pgm-data tui` | Abre Home e a sessão interativa |
| `pgm-data doctor` | Mostra configuração local da fonte, jobs e preload em RAM |
| `pgm-data manual` | Manual em texto, adequado para pipe |
| `pgm-data manual --roff` | Manual em formato Unix man |
| `pgm-data --version` | Versão do executável |
| `pgm-data match --input FILE` | Prepara e executa um job durável |

Sem subcomando, a TUI abre quando stdout é terminal; sem terminal, o programa termina com código 2. `manual` funciona sem abrir armazenamento ou Keychain.

## Configuração e autenticação

```sh
pgm-data bloom configure --token-url https://auth.example.com/token \
  --dat-url https://data.example.com/filter.dat \
  --client-id YOUR_CLIENT_ID --scope reference.read --oauth
pgm-data auth credentials
pgm-data auth get-token
pgm-data auth refresh-token
pgm-data bloom download
```

`bloom configure` aceita `--dat-url` (`--url` é um alias), `--token-url`, `--client-id`, `--scope`, `--oauth [true|false]` e `--allow-http-loopback [true|false]`. Opções omitidas preservam o valor salvo. A antiga `--reset-token-url` só é aceita quando igual à URL comum de token; uma URL de renovação separada é recusada.

`auth credentials` solicita client secret e refresh token opcional em prompts ocultos. `bloom token` configura bearer estático por prompt oculto. Não há flags para tokens, segredos ou chave AES. Os comandos que baixam/consomem DAT pedem a chave AES em um terminal interativo a cada processo.

## Matching e regras

```sh
pgm-data match --input customers.csv --key customer_id \
  --transform sha256 --threads 8 --output results.txt
pgm-data match --input events.parquet --key device_id --transform sha256
pgm-data match --input keys.csv --key '#2' --headers false --delimiter ';'
```

| Opção | Valores e comportamento |
| --- | --- |
| `--input FILE` | CSV ou Parquet; obrigatório |
| `--output FILE_OR_DIRECTORY` | Destino primário; padrão `./result-JOB_ID.txt` |
| `--key NAME` | Nome exato da coluna ou índice de base 1, como `'#2'`; alias `--key-column` |
| `--headers true\|false` | Presença de cabeçalho CSV |
| `--delimiter CHAR\|tab` | Separador ASCII CSV |
| `--transform none\|sha256\|sha256-raw` | Representação de lookup |
| `--trim true\|false` | Remover espaços externos apenas para lookup |
| `--threads N` | 1–256 workers; usa padrão salvo se omitida |

Regras omitidas por `match` e `job create` usam os padrões salvos. Para o produtor `bloom build`, os padrões são os nativos. Proteja `'#2'` com aspas no shell.

## Jobs

```sh
pgm-data job create --input customers.csv --key customer_id --transform sha256
pgm-data job list
pgm-data job status JOB_ID
pgm-data job run JOB_ID --threads 4
pgm-data job resume JOB_ID --threads 8
pgm-data job threads JOB_ID --threads 2
pgm-data job checksum JOB_ID
pgm-data job export JOB_ID --output exported-results.txt
pgm-data job delete JOB_ID --yes
```

`run` e `resume` têm o mesmo comportamento. Jobs podem ser selecionados por UUID ou prefixo sem ambiguidade. `create` fixa o destino no diretório de criação; não possui `--output`. `match --output` permite escolher o destino primário. `job export` cria uma cópia adicional e, por padrão, usa o diretório atual. A CLI pausa com **Ctrl+C**; não há subcomando `job pause` na interface atual.

## Produtor e inspeção

```sh
pgm-data bloom build --input members.csv --key member_id \
  --transform sha256 --output native.dat
pgm-data bloom inspect native.dat --max-memory-mib 512
```

São operações sobre arquivos locais sem criptografia. `inspect` mostra JSON, incluindo `wire_format`, parâmetros e fingerprint. Não descriptografa PGMENC01.

## Saídas e códigos

| Código | Significado |
| --- | --- |
| 0 | Comando concluído; uma pausa graciosa também pode retornar 0 |
| 1 | Erro de execução |
| 2 | Erro de argumentos do Clap ou lançamento interativo sem terminal |

Para confirmar processamento completo, consulte `job status` e exija `state = COMPLETED`; o código 0 isolado não basta. As linhas de matching ficam no arquivo de resultado, não em stdout.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
