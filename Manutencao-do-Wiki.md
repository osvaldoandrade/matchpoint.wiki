# Manutenção do Wiki

Este Wiki é a documentação canônica do MatchPoint. O repositório principal mantém links de entrada, avisos legais e ajuda integrada ao programa. Guias, contratos e procedimentos completos são mantidos aqui.

## Editar pelo GitHub

Abra a página, escolha **Edit**, revise em **Preview** e salve com uma mensagem que descreva a alteração. Verifique os links e a navegação depois de salvar. A leitura do Wiki é pública; a escrita segue as permissões do repositório e fica restrita aos responsáveis autorizados.

## Editar pelo Git

O Wiki é um repositório separado do código:

```sh
git clone https://github.com/osvaldoandrade/matchpoint.wiki.git
cd matchpoint.wiki
git branch --show-current
git pull --ff-only
```

Edite arquivos `.md` na raiz. O nome do arquivo determina o endereço da página; mantenha slugs estáveis, sem acentos ou caracteres especiais, e títulos em português no conteúdo. `_Sidebar.md` define a navegação e `_Footer.md` define o rodapé.

```sh
git diff --check
git diff
git add Home.md _Sidebar.md PAGINA-ALTERADA.md
git commit -m "Clarify matching recovery workflow"
git push origin HEAD
```

`PAGINA-ALTERADA.md` é um marcador: substitua pelos arquivos editados. Publique na branch padrão do **Wiki**, consultada com `git branch --show-current`; ela não precisa ter o mesmo nome da branch do código. Branches de trabalho só aparecem aos leitores quando suas alterações chegam à branch padrão do Wiki.

## Revisar uma alteração

| Mudança | Páginas a conferir |
| --- | --- |
| Comando ou opção | Referência CLI, Primeiros passos, ajuda integrada |
| Configuração | Configuração, Autenticação, Downloads |
| Regra ou formato | Datasets, contratos DAT, PGMENC01, fixtures |
| Job/resultado | Jobs, Resultados, Operação |
| Memória/performance | Arquitetura, Memória, Desenvolvimento |
| Build/distribuição | Instalação, Desenvolvimento, Distribuição macOS |

Mantenha exemplos executáveis, URLs fictícias e segredos ausentes. Diferencie contrato suportado, teste sintético, medição local e validação real da integração. Não publique promessas de desempenho nem marque uma distribuição como pronta só porque o build passou.

## Histórico e recuperação

Use `git log` e `git show` no clone do Wiki para revisar versões. Para desfazer conteúdo publicado, prefira um novo commit de correção ou `git revert` revisado; preserve o histórico e evite force-push.

Mudanças no código e no Wiki têm commits separados. Faça referência cruzada pelos hashes quando houver alteração de comportamento e valide a documentação contra a versão executável correspondente. Guarde um clone atualizado para backup e revisão offline.

**Referência da plataforma:** [editar páginas localmente](https://docs.github.com/en/communities/documenting-your-project-with-wikis/adding-or-editing-wiki-pages), [sidebar e footer](https://docs.github.com/en/communities/documenting-your-project-with-wikis/creating-a-footer-or-sidebar-for-your-wiki).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/Glossario-e-FAQ)
