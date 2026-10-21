# Downloads, limites e retries

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Downloads-e-retries) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Downloads-and-retries) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Descargas-y-reintentos)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Downloads-e-retries) para usar o endereço com idioma.

O download obtém uma referência binária para o job; a comparação dos identificadores só começa depois da autenticação e validação completa. As transferências de DAT usam **HTTP/1.1 com TLS verificado**. O cliente de OAuth mantém sua configuração própria.

## Escolher o modo

| Modo | Uso | Exigência do servidor |
| --- | --- | --- |
| Single GET | Padrão; uma resposta em streaming | Corpo DAT binário completo |
| Parallel GET | Partes em conexões limitadas | Range preciso, tamanho conhecido e ETag forte |
| Multipart POST | Endpoint que exige metadados de formulário | Contrato multipart explícito |

Escolha em **Settings → API → Download request**. Paralelismo HTTP e threads de matching são configurações independentes.

### Parallel GET

O primeiro pedido sonda `Range: bytes=0-0`. Uma resposta 206 deve ter `Content-Range` exato, total limitado e ETag forte. Cada parte envia `Range` e `If-Match` e precisa devolver os mesmos ETag/total, faixa exata e quantidade exata de bytes.

Se a **sonda inicial** devolver 200, o cliente consome essa mesma resposta como fluxo único, sem um GET extra. Uma parte posterior com 200, ETag ausente/fraco ou versão/faixa inconsistente aborta. Use Single GET quando não houver suporte ao contrato de Range exigido.

### Multipart POST

`download_form` recebe um objeto JSON de valores string, por exemplo:

```json
{"format":"dat","compression":"gzip"}
```

Até 16 campos, 4.096 bytes combinados; nomes de 1–64 bytes com letras, números, `_`, `.` e `-`; valores de até 2.048 bytes sem controles. São metadados persistidos, **não secretos**. Não há arquivos binários no formulário; a autorização fica no header. O cliente gera boundary e `Content-Type`.

POST não é um modo paralelo e não repete automaticamente corpo interrompido ou erro transitório. A recuperação inicial de 401 é limitada separadamente.

## Orçamento de tempo e tentativas

| Limite | Padrão | Cobertura |
| --- | --- | --- |
| Conexão | 10 s | Estabelecimento da conexão |
| OAuth | 60 s | Pedido de token |
| DAT total | 600 s | Pedidos, partes, esperas de retry, recuperação 401 e leitura do corpo |
| Body idle | 60 s | Espera pelo próximo chunk do corpo |
| GET retries | 2 | Orçamento global do DAT, compartilhado por todas as partes |

O DAT total começa depois da aquisição inicial de token do job e não inclui a descriptografia/decodificação em memória após a transferência. Body idle não limita a espera pelos headers. Configurações antigas sem deadline DAT explícito usam pelo menos 600 s e preservam um timeout antigo maior.

GET 429/502/503/504, interrupções e idle do corpo compartilham o mesmo orçamento com backoff exponencial e jitter. Um erro em cada parte não multiplica o número de retries. `Retry-After` inteiro de até 30 s é respeitado; valores maiores, datas ou instruções inválidas encerram a tentativa em vez de antecipar um retry proibido.

## Recuperar corpo interrompido

Com ETag forte e total conhecido, o cliente mantém o prefixo em RAM bloqueada e pede somente o sufixo com Range/If-Match. A resposta deve repetir versão, faixa, total e contagem. Sem um validador seguro, o prefixo é zerado antes de recomeçar o GET completo. Um 200 na recuperação de fluxo único substitui o prefixo; partes paralelas continuam exigindo 206 exato.

Headers/body consistentes não dispensam AES-GCM e checksums. Redirecionamentos e `Content-Encoding` transparente são rejeitados: sirva o GZip do DAT como bytes binários, sem recompressão HTTP intermediária.

## Após esgotar as tentativas

O job preparado permanece disponível para **R** ou `job resume`. HTTP 504 é resposta do gateway; ampliar o timeout local não altera o prazo do servidor. Queda de velocidade ou reset de stream sozinho não comprova rate limit. Use status 429, Retry-After e evidência do provedor para essa conclusão.

Veja [Diagnóstico operacional](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Operacao-e-diagnostico).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
