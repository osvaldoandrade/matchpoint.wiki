# Resultados e integridade

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Resultados-e-integridade) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Results-and-integrity) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Resultados-e-integridad)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Resultados-e-integridade) para usar o endereço com idioma.

Um job completo produz **uma linha por registro da entrada**, na mesma ordem, incluindo duplicatas. A chave escrita é a original, mesmo quando o lookup usa trim ou SHA-256.

```text
customer-000042: true
customer-000099: false
customer-000042: true
"key:with:separator": false
```

Os exemplos mostram a sintaxe; não afirmam a presença dessas chaves em uma referência.

## Interpretar o booleano

| Valor | Interpretação |
| --- | --- |
| `false` | As sondagens excluem a chave da referência, sob as mesmas regras de representação |
| `true` | Todos os bits consultados estão presentes; pode haver falso positivo |

O DAT nativo declara alvo de 0,1% de falsos positivos. O leitor do provedor aceita alvo nominal até esse limite. É uma propriedade probabilística de projeto, não a taxa observada garantida em cada arquivo. Positivos que exijam certeza precisam de validação em uma fonte autoritativa. O resultado descreve o snapshot, não uma base em tempo real.

O arquivo não tem cabeçalho. Chaves com dois-pontos, barras invertidas, aspas, controles ou espaços externos usam escape de string JSON antes de `: true|false`. Isso mantém uma linha física por registro, inclusive para chaves que vieram de CSV multilinha.

## Resultado primário e exportação

| Operação | Destino |
| --- | --- |
| New Job, `match`, `job create` | `./result-JOB_ID.txt`, fixado no diretório de criação |
| `match --output FILE` | Arquivo primário escolhido |
| `match --output DIRECTORY` | Diretório existente com nome gerado por UUID |
| E ou `job export` | Cópia adicional; padrão no diretório atual |
| Job histórico sem `output_path` | Localização interna original |

Jobs exibe o caminho **absoluto** do resultado. Retomar a partir de outra pasta não muda o destino primário. Exportar para o próprio arquivo primário verifica e informa o mesmo arquivo sem copiá-lo.

A publicação final é atômica e não sobrescreve destino existente, inclusive links simbólicos pendentes. A cópia entre sistemas de arquivos usa estágio exclusivo no destino. Parciais permanecem no armazenamento do job e não são resultados completos.

## Confirmar integridade

```sh
pgm-data job status JOB_ID
pgm-data job checksum JOB_ID
pgm-data job export JOB_ID --output verified-copy.txt
```

Confirme `COMPLETED` e `SHA-256 MATCH`. `checksum` confere a entrada copiada e o resultado publicado; para jobs incompletos, confere o parcial confirmado quando aplicável. Exportação exige estado completo e verificação válida.

Checksums detectam corrupção e mudanças; não provam identidade do produtor. O envelope GCM autentica o DAT com a chave compartilhada. Um erro de parsing, chave, checksum ou I/O interrompe o job; ele nunca é traduzido em `false`.

Ao excluir o estado de um job, o resultado primário externo e suas exportações são preservados. Guarde essas saídas conforme sua política de retenção: elas contêm as chaves originais em texto, sem criptografia da aplicação.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
