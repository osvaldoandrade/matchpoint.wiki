# Fixtures e contratos de teste

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Fixtures-e-contratos-de-teste) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Fixtures-and-test-contracts) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Fixtures-y-contratos-de-prueba)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Fixtures-e-contratos-de-teste) para usar o endereço com idioma.

Os vetores do repositório são pequenos e sintéticos. Eles verificam interoperabilidade de bytes e rejeição de erros sem carregar uma referência operacional nem identificar pessoas reais.

## Vetores nativos

Em `tests/fixtures/bloom/`, os arquivos `python-v1-0.dat`, `python-v1-1.dat` e `python-v1-2.dat` foram gerados de forma independente com Python stdlib (`hashlib`, `struct`, `gzip`). Representam identity, SHA-256 hex e SHA-256 raw.

Parâmetros: seed `00..0f`, 4.096 bits, 16 sondagens, capacidade 4, inseridos 4, alvo 0,001, sem normalização. Chaves sintéticas: `00012345678`, `partner-abc`, `a:b` e `ç`. Os casos exercitam zeros iniciais, separadores e UTF-8.

## Vetores de provedor

`provider-v1.dat` e `provider-v1.dat.gz` representam os mesmos digests sintéticos. Parâmetros: 19.176 bits (alinhados a bytes, não múltiplo de 64), 13 sondagens, capacidade 1.000, inseridos 4 e FPP nominal 0,0001.

O [arquivo de vetores](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/provider-v1-vectors.json) registra digests, posições de sondagens e controles negativos. A geração usa header `>8sIIIIQQQdQ`, bits LSB-first, h1/h2 big-endian e wrap u64. Nenhum bit de provedor real faz parte desses arquivos.

## Vetores PGMENC01

`aes-gcm-vectors.json` e `*-gcm*.enc` são produzidos com Python `cryptography` AESGCM mais `struct/hashlib`, independentemente do reader Rust. O header inteiro é AAD, o nonce começa no offset 32 e o SHA externo fecha o envelope. Os hashes do trailer e do arquivo inteiro são registrados separadamente.

```sh
python3 tests/fixtures/bloom/generate_encrypted_vectors.py
```

`cryptography` é necessário apenas para regenerar esses vetores. Revise qualquer alteração de bytes e metadados juntos. Chaves e nonces públicos de fixtures nunca devem ser usados em produção. O envelope vazio verifica framing/autenticação, não um Bloom utilizável.

## Datasets grandes locais

Arquivos em `test-data/` são artefatos locais ignorados pelo Git. Uma fixture sintética de referência usa um milhão de SHA-256 lowercase hex de identificadores distintos de 11 dígitos, sem pontuação, sal ou newline no valor hashado; seu CSV tem cabeçalho `cpf_sha256`. Para esse tipo de coluna já hashada, use `none` ao consultar o DAT de provedor, evitando hash duplo.

Esses arquivos grandes não são dependência da suíte normal. Para uma fixture local nova, registre semente/algoritmo, contagem, codificação, checksum e validação independente, sem incorporar dados de pessoas ou conteúdo operacional ao repositório.

## Contrato simulado da biblioteca histórica

`ContractMode::SimulatedFixtureV1` se aplica exclusivamente ao adaptador de testes de loopback da biblioteca. Não é o contrato de matching da CLI atual.

| Pedido/resposta | Regra do fixture |
| --- | --- |
| Token | POST JSON a `/oauth/token`; resposta Bearer com expiração |
| Intenção sintética | POST JSON a `/v1/intent`, campo `cpf` de teste |
| Idempotência opcional | Header `Idempotency-Key` com `job_id:row_id`, sem identificador |
| Evidência de resposta | `fixture_version = 1`, `disposition = closed`, `request_id` e `customer_evidence` opcional |
| Evidência de cliente | `customer` / `not_customer` / nulo; apenas evidência explícita determina o booleano |

Respostas fora desse contrato não inventam sucesso de negócio. A execução depende de loopback, modo de teste e contrato explícito. Veja [simulador](https://github.com/osvaldoandrade/matchpoint/blob/main/src/sim.rs), [contratos de domínio](https://github.com/osvaldoandrade/matchpoint/blob/main/src/domain/mod.rs) e [pipeline de teste](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/pipeline.rs).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
