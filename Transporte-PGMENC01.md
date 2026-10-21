# Contrato de transporte PGMENC01

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-PGMENC01-transport) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Transporte-PGMENC01)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01) para usar o endereço com idioma.

O DAT entregue à aplicação é um envelope autenticado **AES-256-GCM**. Todos os inteiros são unsigned **big-endian**. O payload sem criptografia é um DAT nativo ou do provedor, raw/GZip conforme seu formato.

## Estrutura do corpo HTTP

```text
header[32] || nonce[12] || ciphertext[N] || GCM_tag[16] || SHA256_trailer[32]
tamanho total = N + 92
```

| Offset | Bytes | Conteúdo |
| --- | --- | --- |
| 0 | 8 | ASCII `PGMENC01` |
| 8 | 4 | Versão = 1 |
| 12 | 4 | Algoritmo = 1, AES-256-GCM |
| 16 | 8 | Comprimento `N` do DAT serializado sem criptografia |
| 24 | 8 | Reservados zero |
| 32 | 12 | Nonce/IV |
| 44 | N | Ciphertext |
| `44 + N` | 16 | Tag GCM |
| `60 + N` | 32 | SHA-256 de todos os bytes anteriores |

O header completo `body[0..32]` é o **AAD**. O nonce deve ser único a cada criptografia com a mesma chave.

## Ordem obrigatória de validação

1. Exigir pelo menos 92 bytes e validar magic, versão, algoritmo e zeros reservados.
2. Validar, sem overflow, `N + 92 == tamanho do corpo`.
3. Comparar `SHA256(body[0..len-32])` com o trailer `body[len-32..len]`.
4. Abrir GCM com chave de 32 bytes, nonce `body[32..44]`, ciphertext/tag `body[44..len-32]` e **AAD exato `body[0..32]`**.
5. Só depois autenticar o layout interno, descomprimir quando aplicável e validar checksum/limites do Bloom.

O SHA-256 do arquivo inteiro é diferente do trailer e não substitui GCM. Um atacante que recalcule o SHA público ainda precisa passar na autenticação GCM.

## Chave e falhas

A chave digitada é Base64 padrão com padding de exatamente 32 bytes, normalmente 44 caracteres. O **corpo HTTP é binário**, não Base64. Não há derivação de senha, CBC, seleção automática de algoritmo, nonce/tag de tamanho variável ou fallback para AAD vazio/header ausente.

Chave, header, tamanho, SHA, nonce, ciphertext ou tag incorretos interrompem o carregamento. Uma sessão criptografada não aceita resposta plaintext como fallback. A chave fica local e nunca integra pedido HTTP, Settings ou job.

O fingerprint usado na retomada é o digest do Bloom verificado, **não** o trailer PGMENC01 nem o hash de todo o ciphertext. Dois envelopes com nonces diferentes podem representar a mesma referência lógica.

## Interoperabilidade

Veja [vetores sintéticos independentes](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/aes-gcm-vectors.json) e [gerador Python](https://github.com/osvaldoandrade/matchpoint/blob/main/tests/fixtures/bloom/generate_encrypted_vectors.py). O vetor vazio valida apenas o framing autenticado e não é um Bloom válido. As chaves públicas de teste não são credenciais operacionais.

**Implementação:** [validação e abertura GCM](https://github.com/osvaldoandrade/matchpoint/blob/main/src/matching/crypto.rs).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
