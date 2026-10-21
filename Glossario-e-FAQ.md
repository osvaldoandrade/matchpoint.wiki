# Glossário e perguntas frequentes

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Glossary-and-FAQ) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Glosario-y-FAQ)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ) para usar o endereço com idioma.

## Vocabulário

| Termo | Significado no MatchPoint |
| --- | --- |
| Dataset | Arquivo CSV/Parquet que fornece os registros de entrada |
| Chave | Valor da coluna escolhida, preservado na saída |
| Regra | Seleção de coluna, parsing e transformação explícitos |
| DAT | Artefato serializado da referência de matching |
| Bloom filter | Estrutura compacta e probabilística de pertinência |
| Snapshot | Referência imutável validada, identificada por fingerprint |
| Fingerprint / pin | SHA-256 lógico do Bloom fixado no job |
| PGMENC01 | Envelope AES-256-GCM que protege o DAT em trânsito |
| AAD | Header autenticado pelo GCM, sem ser ciphertext |
| Job | Unidade durável com UUID, entrada copiada, regra, referência e destino |
| Checkpoint | Posição, contadores e prefixo de saída confirmados para retomada |
| Preload | DAT verificado em RAM para consumo por um único próximo job |
| Resultado primário | Arquivo completo publicado no destino fixado na criação |
| Exportação | Cópia adicional de um resultado completo e verificado |
| FPP | Probabilidade nominal de falso positivo do projeto do filtro |

## Por que o comando ainda é pgm-data?

O produto se chama MatchPoint. O nome do executável, crate e armazenamento preserva a compatibilidade com instalações, scripts e jobs existentes.

## Posso usar identificadores que não sejam de clientes?

Sim. A chave pode representar produtos, dispositivos, contas ou eventos. O requisito é uma representação compatível com o produtor da referência. Veja [Datasets e regras](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Datasets-e-regras).

## `true` confirma presença?

Indica possível presença. Bloom filters têm falsos positivos; validação exata exige uma fonte autoritativa. `false` vale para o snapshot e para as regras acordadas, não para uma base externa em tempo real.

## A aplicação envia meu dataset ao servidor?

O fluxo de matching obtém token e DAT; a comparação das chaves acontece localmente. Entradas e saídas ficam no disco local e precisam de proteção apropriada.

## Posso executar tudo de forma não interativa?

A CLI prepara, lista e inspeciona jobs, mas comandos de consumo/download exigem prompt oculto da chave AES em terminal. Não há flags nem variável de ambiente para injetá-la. Não prometa uma automação headless de matching sem definir outra solução de custódia da chave.

## Posso retomar offline depois de fechar o programa?

Não há cache DAT em disco. Pausa dentro do mesmo processo mantém a referência; após fechar, a retomada depende de novo download do snapshot exato. Veja [Jobs e recuperação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao).

## Posso abrir um DAT local cifrado com inspect?

`bloom inspect` lê DAT local sem criptografia, raw/GZip conforme o formato. PGMENC01 é aberto no fluxo autenticado de download. O produtor deve validar o envelope com implementação compatível e os [vetores do contrato](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01).

## Mais threads ou conexões sempre ajudam?

Não. Threads de CPU e paralelismo HTTP afetam partes diferentes do fluxo. Parsing, hashing, disco, memória e limites do endpoint podem dominar. Comece com os padrões e compare com uma linha de base.

## Onde ficou meu resultado?

Consulte o caminho absoluto em Jobs ou `job status`. Novos jobs fixam `./result-JOB_ID.txt` no diretório de criação. A pasta usada ao retomar não move esse arquivo. E/`job export` cria uma cópia adicional.

## Excluir um job apaga o dataset original ou o resultado externo?

Não. Exclui a cópia interna e o estado daquele job. Preserva entrada original, resultado primário externo e exportações. A exclusão interna exige confirmação e não possui desfazer sem backup.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
