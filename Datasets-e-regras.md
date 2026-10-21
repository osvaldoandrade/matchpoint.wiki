# Datasets e regras de matching

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Datasets-e-regras) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Datasets-and-rules) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Datasets-y-reglas)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Datasets-e-regras) para usar o endereço com idioma.

O domínio do identificador é livre: clientes, dispositivos, produtos, contas ou eventos. Selecione uma coluna e reproduza exatamente a representação usada pelo produtor da referência.

## Formatos aceitos

| Formato | Seleção da chave | Observações |
| --- | --- | --- |
| CSV | Nome exato de cabeçalho ou `#N` de base 1 | Cabeçalho, delimitador e trim são explícitos |
| CSV sem cabeçalho | `#N` | Use `--headers false` |
| Parquet | Nome exato ou `#N` de coluna de primeiro nível | Strings UTF-8 ou inteiros com representação decimal |

O leitor Parquet projeta apenas a coluna selecionada em lotes de até 8.192 linhas. Suporta uncompressed, Snappy, GZip, LZ4, Zstd e Brotli. Nulos, floats e chaves aninhadas são recusados. Use strings quando zeros à esquerda fizerem parte da identidade.

O parser CSV respeita aspas, escapes e campos multilinha. Ele não divide o arquivo em linhas brutas para paralelizar. Chave vazia, coluna ausente, cabeçalho selecionado duplicado e CSV inválido interrompem a operação. Chaves devem ter de 1 a 4.096 bytes UTF-8.

## Escolher a transformação

| Referência | Entrada | Transformação |
| --- | --- | --- |
| Nativa | Bytes UTF-8 usados sem hash | `none`, se foi assim que o DAT foi produzido |
| Nativa | Identificadores a transformar em SHA-256 hex | `sha256`, igual ao produtor |
| Nativa | Identificadores a transformar em digest binário | `sha256-raw`, igual ao produtor |
| Provedor v1 | Identificadores originais | `sha256` ou `sha256-raw` |
| Provedor v1 | Digest SHA-256 já em 64 caracteres hex | `none` |

Para o DAT nativo, hex e digest binário são representações diferentes. Para o DAT do provedor, a consulta usa os 32 bytes do digest; texto hex existente é decodificado diretamente. Não aplique SHA-256 uma segunda vez a uma coluna já hashada.

`--trim true` remove espaços Unicode externos **somente para lookup**. Não há remoção automática de pontuação, mudança de caixa ou conversão numérica de strings. O resultado preserva a chave original. Um DAT nativo carrega transform/trim e recusa regras incompatíveis.

## Exemplos

```sh
pgm-data match --input customers.csv --key customer_id --transform sha256
pgm-data match --input hashes.csv --key customer_sha256 --transform none
pgm-data match --input events.parquet --key device_id --transform sha256 --threads 8
pgm-data match --input legacy.csv --key '#2' --headers false --delimiter ';'
pgm-data match --input keys.tsv --key identifier --delimiter tab --trim true
```

Os comandos de matching solicitam a chave AES em prompt oculto e usam a fonte previamente configurada. Para chaves compostas, gere antes uma coluna string determinística e combine com o produtor a ordem, o separador, a codificação e o escape.

## Preparação e identidade

O job copia a entrada para seu armazenamento e registra SHA-256, regra e contagem. Uma retomada valida a cópia e a regra fixadas. Alterar o arquivo original depois da preparação não altera a cópia do job. Preserve espaço para o dataset original, a cópia interna e o resultado.

Veja [Resultados e integridade](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Resultados-e-integridade) e [Produção de DAT](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Producao-de-DAT).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
