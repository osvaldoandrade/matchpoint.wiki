# Interface do terminal

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Interface-terminal) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Terminal-interface) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Interfaz-de-terminal)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Interface-terminal) para usar o endereço com idioma.

Abra `pgm-data tui` ou execute `pgm-data` em um terminal interativo. A Home começa em **Sign in**. Ações que precisam da referência só ficam disponíveis depois da autenticação.

## Fluxo de trabalho

```mermaid
flowchart LR
    A[Sign in] --> B[Home]
    B --> C[New Job]
    C --> D[Preparação e DAT]
    D --> E[Jobs e atividade]
    E --> F[Resultado completo]
    B --> G[Settings]
    E --> H[Pausa]
    H --> E
```

**New Job** contém caminho do dataset, coluna-chave, transformação e threads. Os padrões de cabeçalho, delimitador e trim ficam em **Settings → Rules**. O job mantém uma cópia dessas regras, mesmo se os padrões forem alterados depois.

## Atalhos por contexto

| Contexto | Tecla | Ação |
| --- | --- | --- |
| Qualquer tela | F1 | Abrir o manual pesquisável |
| Qualquer tela | Ctrl+C | Encerrar com cancelamento e limpeza coordenados |
| Home antes do login | F2 | Abrir configuração avançada |
| Home | N / J / S | New Job / Jobs / Settings |
| Home autenticada | L | Encerrar a sessão local |
| Home | Tab / Shift+Tab, setas | Selecionar uma opção |
| Jobs | ↑ / ↓ | Selecionar job |
| Jobs | R / P | Executar ou retomar / pausar com segurança |
| Jobs | T | Alterar threads do job parado |
| Jobs | K / E | Verificar checksums / exportar cópia adicional |
| Jobs | X ou Delete | Abrir confirmação de exclusão |
| Jobs | D | Pré-carregar DAT para o próximo job |
| Formulários | Tab / Shift+Tab | Mover entre campos |
| Formulários | Ctrl+U | Limpar o campo em foco |
| Settings | Ctrl+S | Salvar a aba atual |
| Fora de editores | Q | Sair |

Letras digitadas em um campo são texto; atalhos não devem ser usados como se o campo estivesse fora de edição. **Esc** retorna ou cancela conforme o contexto. Na confirmação de exclusão, **Cancel** é a opção inicial.

## Paleta de comandos

Fora dos formulários, `/` abre sugestões. Use setas para selecionar, **Tab** para completar, **Enter** para executar e **Esc** para fechar.

```text
/new      /jobs      /settings   /help
/download /run       /pause      /threads
/token    /refresh   /delete     /quit
```

A paleta expõe ações do aplicativo. Segredos e argumentos arbitrários não pertencem a ela. `/token` e `/refresh` exigem sessão autenticada.

## Ler a atividade

**LIVE ACTIVITY** distingue cópia e leitura da entrada, token, espera por headers do DAT, transferência/retry, descriptografia, verificação e matching. Ela mostra tempo real mesmo quando o servidor ainda não enviou bytes. Total desconhecido não produz percentual artificial.

## Manual e aparência

No F1, use **Tab/Shift+Tab** ou **h/l** para capítulos, **j/k** para linhas, **Space/b** para páginas, `/` para busca e **n/N** para resultados. **q/Esc** restaura a tela anterior e seu formulário. A busca do manual não executa comandos.

**Settings → Appearance** oferece IBM VGA/Menlo, tamanho de 12 a 28, movimento de 0 a 3 e cenas visuais. A fonte do terminal exige reabrir o launcher Ghostty; o aplicativo não muda a fonte da janela atual. No Ghostty, **Cmd +/−** ajusta o tamanho e **Cmd 0** restaura o padrão.

A fonte PxPlus IBM VGA 8x16 é de VileR, distribuída sem modificação sob CC BY-SA 4.0. Os avisos e a licença permanecem em `assets/fonts/`.

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
