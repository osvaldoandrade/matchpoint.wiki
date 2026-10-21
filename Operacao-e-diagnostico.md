# Operação e diagnóstico

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Operacao-e-diagnostico) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Operations-and-diagnostics) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Operacion-y-diagnostico)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Operacao-e-diagnostico) para usar o endereço com idioma.

Comece pelo UUID do job, pela fase **LIVE ACTIVITY** e pela última mensagem. A ausência de progresso de linhas durante OAuth ou download não significa que o matching local esteja travado.

## Diagnóstico por sintoma

| Sintoma | O que verificar | Próxima ação |
| --- | --- | --- |
| Home permanece bloqueada | URL de token, identidade, segredo, escopo e resposta Bearer válida | Corrigir e tentar Sign in novamente |
| Chave Base64 rejeitada | Base64 padrão com padding e exatamente 32 bytes decodificados | Digitar a chave correta no campo mascarado |
| Headers demorados | Fase, relógio, último status e deadline DAT | Aguardar dentro do prazo ou pausar; não confundir com body idle |
| 401 no DAT | Autorização e perfil | Corrigir sessão; recuperação automática é limitada |
| 429 persistente | Retry-After e limites do provedor | Reduzir carga e respeitar a política do serviço |
| 502/503/504 persistente | Saúde e prazos do gateway/provedor | Corrigir do lado do serviço; depois retomar o mesmo UUID |
| Corpo interrompido | Bytes recebidos/esperados, categoria estática e orçamento de tentativas | Usar recuperação limitada; preservar job |
| ETag ou Range inconsistente | Suporte real do endpoint ao modo paralelo | Ajustar para Single GET ou corrigir o servidor |
| Header/comprimento/SHA PGMENC01 inválido | Envelope e bytes entregues pelo servidor | Corrigir o arquivo/transferência antes de trocar chave |
| Falha GCM após SHA válido | Chave, nonce, AAD e produtor | Sair com L e corrigir chave/fonte; não ignorar tag |
| Bloom inválido após GCM | Formato raw/GZip, header interno, checksum e limites | Corrigir o DAT; não usar HTML/JSON como corpo |
| Regra incompatível ou digest inválido | Transformação, trim e coluna selecionada | Corrigir o dataset/regra e criar job quando necessário |
| Fingerprint diferente na retomada | Snapshot ofertado vs. snapshot fixado | Restaurar o original ou criar outro job |
| Memória bloqueada negada | Limite do sistema, RAM residente e jobs pausados | Liberar referências/ajustar capacidade; não criar fallback em disco |
| Destino já existe | Caminho primário/exportação e possíveis links | Escolher novo destino; não sobrescrever |
| Disco cheio ou permissão | Espaço para snapshot, parcial e resultado | Corrigir armazenamento e retomar o checkpoint preservado |
| Job está em uso | Outra execução detém lock | Pausar/encerrar o dono antes de retomar ou excluir |

## Rotina segura de recuperação

1. Pause ou aguarde o worker parar.
2. Registre UUID, fase, status HTTP, horário e categoria estática sem incluir segredos ou identificadores.
3. Consulte `pgm-data job status JOB_ID` e o caminho de resultado.
4. Corrija a causa; preserve a entrada, o checkpoint e a identidade do filtro.
5. Execute `pgm-data job resume JOB_ID` ou R na TUI.
6. Confirme `COMPLETED`, confira `job checksum` e só então use a saída como completa.

Não edite manualmente pins, contadores ou hashes para forçar retomada. Não converta uma falha em um resultado negativo.

## Logs e diagnóstico local

`matching/events.log` registra eventos de ciclo de vida, fases e categorias sem valores de chave ou credenciais. `pgm-data doctor` é local: configuração presente e preload verificado não comprovam disponibilidade atual da API.

Evite compartilhar o `job status` ou arquivos de entrada sem revisão; eles podem revelar caminhos e metadados de trabalho. Resuma evidências com os mínimos campos necessários. Use o [glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ) para alinhar os termos com a equipe responsável pelo produtor.

## Arquivos a preservar

Preserve o diretório completo do job e seus checkpoints, configurações externas e resultados fora do armazenamento. Em caso de reinstalação, veja [Distribuição macOS](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Distribuicao-macOS). O backup não contém DAT nem chave AES; a recuperação de um job após reinício ainda depende do snapshot original.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
