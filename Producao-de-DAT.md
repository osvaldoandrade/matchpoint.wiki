# Produzir e servir um DAT

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Producao-de-DAT) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Producing-DAT-files) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Produccion-de-DAT)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Producao-de-DAT) para usar o endereço com idioma.

O produtor define a referência; o consumidor precisa usar a mesma seleção, representação e transformação da chave. O builder fornecido gera o formato **nativo PGMBLOOM v1** em GZip. Ele não reescreve snapshots do formato do provedor.

## Gerar e verificar o formato nativo

```sh
pgm-data bloom build --input members.csv --key member_id \
  --transform sha256 --output native.dat
pgm-data bloom inspect native.dat
```

Também é possível usar Parquet. O builder usa os padrões de regra nativos; informe explicitamente as regras compartilhadas. Ele dimensiona com margem para o alvo declarado de 0,1%, mínimo de 4.096 bits e de 1 a 32 sondagens, e recusa estouro de capacidade.

`build` e `inspect` tratam arquivos locais **sem envelope criptografado**. Não existe subcomando de criptografia na CLI atual. O produtor externo deve envolver os bytes completos do DAT em [PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01) para os downloads da aplicação.

## Responsabilidades da integração

| Item | Requisito |
| --- | --- |
| Codificação | Identificadores UTF-8 ou representação acordada; sem normalização implícita |
| Regras | Coluna, trim e transformação iguais no produtor/consumidor |
| Formato | [Nativo](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-nativo) ou [Provedor v1](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Formato-DAT-provedor), com headers e checksums corretos |
| Criptografia | AES-256-GCM; header inteiro como AAD; nonce único por chave |
| Transporte | HTTPS, corpo binário, sem redirect, sem Content-Encoding automático |
| Autorização | Contrato de token JSON e Bearer aceitos pelo cliente |
| Versionamento | Snapshot e fingerprint estáveis durante um download e disponíveis para retomada |
| Range opcional | ETag forte e respostas 206 exatas; requerido só para o modo paralelo/recuperação segura |

Compartilhe a chave AES por um canal apropriado fora do Wiki. O cliente nunca a envia no download. Um novo nonce GCM pode gerar outro ciphertext do mesmo Bloom; a identidade do job é o fingerprint do **Bloom verificado sem criptografia**, não o SHA do arquivo cifrado inteiro.

## Validar antes de disponibilizar

1. Gere vetores independentes para header, hash e sondagens.
2. Confira o DAT local com `bloom inspect` e compare parâmetros/fingerprint.
3. Confira envelope, AAD e SHA externo com uma implementação independente.
4. Teste uma integração controlada com chaves sintéticas conhecidas e controles negativos.
5. Valide os limites reais de tamanho/memória e a política de snapshot para retomada.

Não publique bits reais da referência, identificadores, credenciais ou chaves no repositório. Os [fixtures do projeto](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Fixtures-e-contratos-de-teste) são sintéticos e servem para interoperabilidade, não para uso operacional.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
