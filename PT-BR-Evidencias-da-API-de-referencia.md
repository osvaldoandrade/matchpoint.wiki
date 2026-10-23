# Evidências do serviço de referência

**Não foi disponibilizado um relatório de pentest da API nesta avaliação.** O repositório analisado implementa o cliente MatchPoint, não a infraestrutura e os controles internos do serviço que emite tokens e entrega a referência. Por isso, scanners do cliente e testes com fixtures não comprovam a segurança do servidor. Situação registrada em 23/10/2026 UTC, para o commit `0399be3e3e33b613cbe89ddc4978a953463928ca`.

## Evidências ainda necessárias

| Informação | Situação nesta revisão | Quem fornece |
| --- | --- | --- |
| FQDN, path, ambiente e porta de token | Não informados; `token_url` é configurável | Proprietário da API |
| FQDN, path, ambiente e porta de DAT | Não informados; `dat_url` é configurável | Proprietário da API |
| Pentest ou avaliação de segurança | Não fornecido; nenhuma atividade ofensiva remota executada | Proprietário da API/equipe avaliadora |
| Data, escopo e versão do pentest; qualificação/independência do executor | Não fornecidos | Proprietário da API |
| Achados por severidade e tratamento/reteste | Não fornecidos | Proprietário da API |
| Certificado/cadeia, terminação TLS e versões aceitas nos hosts reais | Não medidos; TLS 1.2+ do cliente está documentado separadamente | Proprietário da API + rede da implantação |
| Política de emissão, validade, escopos, revogação e rotação de client secret | Contrato client-side conhecido; política server-side não fornecida | Proprietário da API |
| Isolamento entre clientes e autorização da referência correta | Não avaliado no servidor | Proprietário da API |
| Distribuição e rotação da chave AES do DAT | Entrada local documentada; governança de emissão não fornecida | Proprietário da referência |
| Retenção dos logs de token/DAT no provedor | Não fornecida | Proprietário da API |
| Proxy, egress, DNS e TLS inspection na estação | Não inventariados no ambiente real | Implantador |

Não use a ausência do código servidor neste repositório como justificativa para declarar pentest “aprovado” ou “não aplicável”. Se a integração real utilizar o serviço externo, o proprietário deve justificar a aplicabilidade e fornecer a evidência correspondente. O relatório completo pode permanecer em canal restrito; a Wiki pública pode referenciar somente ID, data, escopo e sumário autorizado.

## Pedido objetivo ao proprietário da API

> Para concluir a avaliação da integração, fornecer a identificação dos endpoints de token e DAT (FQDN, path, porta e ambiente), a evidência de TLS/certificados e o relatório ou sumário autorizado da avaliação de segurança mais recente. Identificar data e escopo do teste, versão avaliada, achados abertos/corrigidos, retestes e responsável pelo aceite. Informar o contrato de client credentials/refresh token, a política de validade/rotação/revogação das credenciais, a autorização da referência por cliente e o processo de distribuição/rotação da chave do DAT. Não incluir senhas, tokens, chaves ou dados pessoais no material compartilhável.

## Validação de integração depois de receber as evidências

Com os destinos e a autorização de teste definidos, o responsável pela homologação deve registrar: negociação TLS com validação de certificado e hostname; rejeição de credencial inválida/expirada; aquisição e renovação no contrato JSON; resposta a 401/403; acesso apenas à referência autorizada; integridade do DAT; limites de download; e ausência de identificadores sintéticos nas requisições de matching. A captura de validação deve evitar guardar tokens e usar apenas dados sintéticos.

Esses itens são **critérios de aceitação propostos**, não resultados já obtidos no provedor. A medição de TLS deve identificar separadamente o proxy e o endpoint caso exista inspeção/intermediação. Não registrar os valores de credenciais para provar um teste.

## O que o cliente já permite comprovar

O [contrato de autenticação](PT-BR-Autenticacao-e-segredos), a [política de URL/TLS](PT-BR-Rede-e-fluxo-de-dados), os [limites de download e retries](PT-BR-Downloads-e-retries) e a [validação do envelope PGMENC01](PT-BR-Transporte-PGMENC01) têm implementação e testes no cliente. Essa evidência reduz a parte pendente à integração real e aos controles do fornecedor; não substitui os dados da tabela acima.

---

[← Dossiê de segurança](PT-BR-Seguranca-e-conformidade) · [Relatório local](PT-BR-Relatorio-de-seguranca-2026-10-22)
