# Primeiros passos

**[Português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Primeiros-passos) · [English](https://github.com/osvaldoandrade/matchpoint/wiki/EN-Getting-started) · [Español](https://github.com/osvaldoandrade/matchpoint/wiki/ES-Primeros-pasos)**

> Endereço preservado. Consulte a [página em português](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Primeiros-passos) para usar o endereço com idioma.

Ao concluir este guia, você terá validado a instalação e saberá executar um job completo. O instalador fornece o comando `matchpoint`; o nome `pgm-data` continua disponível para os mesmos comandos.

## 1. Valide a instalação sem acessar serviços

Siga [Instalação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Instalacao) e confirme:

```sh
matchpoint --version
matchpoint --help
```

Crie um pequeno dataset sintético para aprender a selecionar a chave:

```sh
mkdir matchpoint-demo
cd matchpoint-demo
cat > customers.csv <<'CSV'
customer_id,segment
customer-000042,retail
customer-000099,business
customer-000042,retail
CSV
```

É possível validar o produtor local sem credenciais:

```sh
pgm-data bloom build --input customers.csv --key customer_id \
  --transform sha256 --output reference.dat
pgm-data bloom inspect reference.dat
```

`build` gera um DAT nativo binário sem criptografia; `inspect` verifica esse arquivo local e mostra metadados em JSON. O consumo pela aplicação exige a integração descrita a seguir. Não aponte o download criptografado para esse arquivo sem o envelope [PGMENC01](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Transporte-PGMENC01).

## 2. Tenha os dados da integração

Solicite ao responsável pela referência: URL HTTPS de token, URL HTTPS do DAT, client ID, client secret, escopo quando necessário e a chave AES-256 em Base64. Confirme também se as chaves de referência foram transformadas com SHA-256 e quais regras de espaços e codificação foram usadas.

URLs nos exemplos usam `example.com`; substitua-as pelas URLs aprovadas da sua integração. Segredos entram somente nos campos mascarados ou prompts ocultos.

## 3. Abra e configure a interface

```sh
matchpoint tui
```

1. Em Home, pressione **F2**, abra **Settings → API**, preencha **DAT URL** e salve com **Ctrl+S**.
2. Volte à Home e preencha **Client ID**, **Client secret**, **Token URL** e **DAT key**. A chave é Base64 padrão com padding, representando exatamente 32 bytes.
3. Use **Sign in**. Um token válido libera o workspace. A autenticidade da chave AES será verificada ao abrir o primeiro DAT.
4. Pressione **N**. Informe `customers.csv`, chave `customer_id`, transformação correspondente à referência e o número de threads.
5. Pressione **Enter**. O job prepara a entrada, obtém token/DAT, valida o filtro e compara os registros localmente.
6. Em **Jobs**, confirme **COMPLETED**, consulte o caminho absoluto de **Result** e pressione **K** para verificar integridade.

O resultado primário fica em `./result-JOB_ID.txt`, fixado no diretório de início do job. Esse destino continua o mesmo depois de pausar ou reiniciar.

## Alternativa pela CLI no macOS

```sh
pgm-data bloom configure \
  --token-url https://auth.example.com/token \
  --dat-url https://data.example.com/filter.dat \
  --client-id YOUR_CLIENT_ID --scope reference.read --oauth
pgm-data auth credentials
pgm-data match --input customers.csv --key customer_id \
  --transform sha256 --threads 4 --output results.txt
```

A persistência de `auth credentials` usa o Keychain do macOS. Em Linux/WSL2, use o login da TUI, que mantém as credenciais em RAM durante a sessão. `auth credentials` solicita os segredos sem eco. `match` solicita a chave AES sem eco e imprime o estado e o destino do resultado; ele não imprime as linhas do resultado em stdout. Leia [Autenticação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Autenticacao-e-segredos) para entender a diferença entre a sessão da TUI e as credenciais da CLI.

**Se a operação falhar:** preserve o UUID, corrija a causa e retome o mesmo job. Veja [Jobs e recuperação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Jobs-e-recuperacao).

---

[← Central de documentação](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Home) · [Glossário](https://github.com/osvaldoandrade/matchpoint/wiki/PT-BR-Glossario-e-FAQ)
