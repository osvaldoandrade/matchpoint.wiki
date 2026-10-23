# MatchPoint

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Home) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Inicio)**

### Matching local. Dados sob seu controle.

Compare identificadores de arquivos **CSV e Parquet** com grandes coleções de referência. Cada job usa um DAT autenticado e uma referência imutável em memória; a comparação acontece localmente, preservando ordem, duplicatas e as chaves originais.

**[Instalar com um comando](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao)** · **[Começar agora](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Primeiros-passos)** · **[Referência de comandos](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Referencia-CLI)** · **[Resolver um problema](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Operacao-e-diagnostico)**

---

## Encontre seu caminho

| Quero… | Leia |
| --- | --- |
| Avaliar segurança para implantação | [Dossiê e respostas ao questionário](PT-BR-Seguranca-e-conformidade) · [SAST/SCA](PT-BR-Relatorio-de-seguranca-2026-10-22) · [SBOM](PT-BR-SBOM-e-componentes) |
| Instalar e executar a primeira comparação | [Instalação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao) → [Primeiros passos](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Primeiros-passos) |
| Trabalhar pela interface do terminal | [Interface e atalhos](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Interface-terminal) |
| Preparar dados e interpretar resultados | [Datasets e regras](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Datasets-e-regras) · [Resultados e integridade](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Resultados-e-integridade) |
| Configurar a integração e proteger os segredos | [Configuração](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Configuracao) · [Autenticação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Autenticacao-e-segredos) |
| Pausar, retomar ou recuperar um job | [Jobs e recuperação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao) · [Diagnóstico](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Operacao-e-diagnostico) |
| Integrar um produtor de DAT | [Produção de DAT](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Producao-de-DAT) · [Contrato PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01) |
| Entender e evoluir o projeto | [Arquitetura](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Arquitetura) · [Desenvolvimento](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Desenvolvimento-e-testes) |

## O significado do resultado

```text
customer-000042: true
customer-000099: false
customer-000042: true
```

`false` indica ausência na referência consultada, quando produtor e consumidor usam as mesmas regras. `true` indica **possível presença**: Bloom filters admitem falsos positivos. O limite nominal suportado é **0,1%**; isso não equivale a uma garantia de acerto por registro. Os valores acima ilustram apenas o formato.

Erros de entrada, autenticação ou integridade interrompem a operação. Um resultado parcial não é um resultado completo.

## Identidade e compatibilidade

O produto se chama **MatchPoint**. O instalador adiciona o comando `matchpoint`. O executável compilado, o pacote Rust e o namespace de armazenamento continuam como `pgm-data`, preservando comandos e dados existentes. Os rótulos da interface são mantidos em inglês; este Wiki explica o fluxo em português.

A referência operacional é o comportamento da versão **0.1.0**. Use a barra lateral para consultar todos os guias e contratos.
