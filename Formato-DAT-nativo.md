# Contrato PGMBLOOM nativo v1

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-nativo) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Native-DAT-format) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Formato-DAT-nativo)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-nativo) para usar o endereço com idioma.

Um DAT nativo contém um único membro GZip simples, sem filename/comment/extra opcionais. A descompressão produz exatamente um header de **128 bytes** e o array de bits. Inteiros são unsigned **little-endian**; o FPP é IEEE-754 f64 little-endian.

| Offset | Bytes | Conteúdo |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMBLOOM` |
| 8 | 2 | Versão = 1 |
| 10 | 2 | Tamanho do header = 128 |
| 12 | 4 | Algoritmo de hash = 1 |
| 16 | 8 | Bits `m`: positivo e múltiplo de 64 |
| 24 | 4 | Sondagens `k`: 1–32 |
| 28 | 4 | Transformação: 0 UTF-8, 1 SHA-256 hex, 2 SHA-256 raw |
| 32 | 8 | Capacidade esperada positiva |
| 40 | 8 | Inseridos, até a capacidade; duplicatas contam conservadoramente |
| 48 | 8 | Alvo FPP; padrão 0,001 |
| 56 | 16 | Seed |
| 72 | 8 | Bytes do payload = `m / 8` |
| 80 | 32 | SHA-256 de `header[0..80] + header[112..128] + payload` |
| 112 | 4 | Flags: bit 0 = trim; demais zero |
| 116 | 12 | Reservados zero |

## Algoritmo de consulta

```text
digest = SHA256(ASCII("PGMBLOOM/v1") || seed[16] || chave_transformada)
h1 = uint64_le(digest[0..8])
h2 = uint64_le(digest[8..16]) OR 1
para i de 0 até k-1:
    bit = (h1 + i*h2) mod m
    consultar payload[bit/8] & (1 << (bit mod 8))
```

A soma é exata, **sem wrap de u64**; u128 é suficiente. Os bits são LSB-first. A chave só é possível membro quando todos os bits consultados estão ligados.

## Dimensionamento e validação

O builder parte de `m = ceil(-n ln(p) / ln(2)^2)`, arredonda para múltiplo de 64, usa `p=0,0008` para dimensionar contra alvo declarado `0,001`, mínimo de 4.096 bits e `k` ótimo arredondado entre 1 e 32. Os parâmetros precisam respeitar o limite de FPP estimado e a capacidade.

Seed de produção usa 16 bytes aleatórios. Transformação e trim estão no header e devem coincidir com a regra do consumidor. Versão, algoritmo, flags, tamanho, CRC GZip, checksum e memória são validados; bytes extras ou envelopes desconhecidos são erros.

Este layout é diferente do [header de 64 bytes do provedor](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-provedor), embora ambos comecem com `PGMBLOOM`. O cliente detecta explicitamente o layout e não converte um no outro.

**Implementação:** [formato nativo e builder](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/format.rs), [regras](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/rules.rs).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
