# Contrato PGMBLOOM de provedor v1

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-provedor) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Provider-DAT-format) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-proveedor)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-provedor) para usar o endereço com idioma.

Formato de leitura independente do [nativo](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-nativo). O conteúdo sem criptografia é raw ou um membro GZip simples, com **header de 64 bytes**, array de bits e trailer SHA-256 de 32 bytes. Inteiros e f64 são **big-endian**.

| Offset | Bytes | Conteúdo |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMBLOOM` |
| 8 | 4 | Versão = 1 |
| 12 | 4 | Algoritmo digest-probe = 1 |
| 16 | 4 | `k`, de 1 a 32 |
| 20 | 4 | Reservado zero |
| 24 | 8 | `m` bits: positivo e múltiplo de 8 |
| 32 | 8 | Capacidade positiva |
| 40 | 8 | Inseridos, até a capacidade |
| 48 | 8 | FPP nominal finito: `0 < p <= 0,001` |
| 56 | 8 | Reservado zero |
| 64 | `m/8` | Array de bits LSB-first |
| `64 + m/8` | 32 | `SHA256(header + bits)` |

## Digest e sondagens

O lookup usa um digest SHA-256 de 32 bytes. Para entrada original, selecione SHA-256. Para entrada já hashada, selecione None e forneça exatamente 64 caracteres ASCII hexadecimais; letras maiúsculas e minúsculas decodificam os mesmos bytes.

```text
h1 = uint64_be(digest[0..8])
h2 = uint64_be(digest[8..16]) OR 1
para i de 0 até k-1:
    bit = ((h1 + i*h2) mod 2^64) mod m
    consultar payload[bit/8] & (1 << (bit mod 8))
```

O **wrap unsigned de 64 bits é obrigatório**. Não use o seed/domain hashing nem a soma u128 do nativo. Não faça hash novamente do texto hexadecimal existente. Digest inválido ou chave normalizada vazia é erro, não `false`.

## Identidade e rejeição

O trailer verificado identifica o header/payload decodificados e é o fingerprint fixado no job. Mudanças de criptografia ou de compressão não substituem essa identidade por um hash do ciphertext.

Os parâmetros são verificados antes da alocação e precisam caber no orçamento. A validação admite até 1% de diferença relativa entre FPP estimado de projeto e nominal pelo arredondamento de `k`, mantendo o teto absoluto de 0,001. Tamanhos inconsistentes, versão/algoritmo/reservados desconhecidos, GZip extra e checksums inválidos abortam.

O snapshot é imutável: o encoder nativo não insere nem reescreve seus bits. A API de consulta é falível (`Result<bool, Error>`), e os jobs propagam os erros antes de publicar uma saída completa.

**Implementação:** [leitor e consultas](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/format/provider.rs), [vetores independentes](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/provider-v1-vectors.json).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
