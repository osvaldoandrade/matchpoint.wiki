# Distribuição no macOS

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Distribuicao-macOS) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-macOS-distribution) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Distribucion-macOS)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Distribuicao-macOS) para usar o endereço com idioma.

O Makefile oferece instalação de usuário, binários, pacotes e imagem de disco. Gerar um `.pkg` ou `.dmg` localmente não equivale a uma versão assinada, notarizada e publicada.

## Alvos disponíveis

| Alvo | Resultado |
| --- | --- |
| `make build` | Binário release para a máquina atual |
| `make dist` | Binário em `dist/` e SHA256SUMS |
| `make pkg` | Pacote componente sem assinatura |
| `make dmg` | Imagem com pacote, checksum e link de documentação |
| `make sign` | Tenta assinatura Developer ID Application disponível |
| `make notarize NOTARY_PROFILE=...` | Envio ao notarytool e staple |
| `make verify-dist` | Confere checksums e lista o payload do pacote |
| `make install` / `make uninstall` | Instalação/remoção do binário de usuário |

Os identificadores e caminhos do pacote continuam no namespace `pgm-data`. O alvo de nome padrão é `aarch64-apple-darwin`; a variável `TARGET` **rotula o arquivo** e não configura cross-compilation por si só. Compile no ambiente/arquitetura pretendido ou organize explicitamente uma toolchain compatível antes de distribuir outro alvo.

## Produzir um pacote local

```sh
make dist
make pkg
make dmg
make verify-dist
```

`pkgbuild`, `hdiutil`, `codesign` e `notarytool` exigem ferramentas Apple adequadas. A versão usada para nomes e metadados vem de `VERSION`; mantenha-a alinhada ao manifesto. O comando de geração não instala o pacote no sistema.

O payload usa `/usr/local/pgm-data`, com link de acesso quando permitido. O preinstall recusa substituir um binário estrangeiro no local de acesso. O uninstall fornecido remove somente caminhos de instalação previstos e preserva os diretórios de dados do usuário.

## Assinatura e notarização

Use identidades existentes no Keychain e um perfil notarytool previamente configurado. Não coloque senhas, tokens Apple ou certificados privados em variáveis de comandos compartilhados, commits ou Wiki. O alvo de assinatura informa quando não encontra uma identidade; uma mensagem de alvo concluído não é prova de assinatura válida.

A notarytool recebe o DMG já produzido. Confira assinatura, aceite da notarização, staple, checksums finais e uma instalação real antes de chamar o artefato de distribuição pronta. Se modificar um artefato depois de gerar `SHA256SUMS`, regenere e verifique o checksum desse artefato.

## Atualização, dados e retorno de versão

Pare o aplicativo e preserve uma cópia consistente dos jobs, preferências e resultados externos antes de trocar binários. A política atual não armazena DAT em disco; um binário antigo com cache não deve rodar simultaneamente. Voltar o executável não restaura um snapshot removido, segredos de sessão ou dados internos que tenham sido excluídos.

Guarde o último artefato validado e seu checksum fora de `dist/` antes de usar `make clean`, pois esse alvo remove `target/` e `dist/`. A licença da fonte e sua atribuição permanecem em `assets/fonts/` no código-fonte.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
