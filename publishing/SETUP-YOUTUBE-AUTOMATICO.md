# Ligar a publicação automática no YouTube (uma vez, ~15 min)

Depois disso, o GitHub publica sozinho **1 Short por dia (~18h37)** a partir da fila `publishing/queue-youtube.csv`, que os agentes abastecem. Sem senha, sem o seu PC ligado, sem custo (GitHub Actions grátis + API do YouTube grátis).

Você vai gerar 3 valores (ID do cliente, chave secreta do cliente e token de atualização) e colá-los **só no GitHub** (Secrets). **Não cole esses valores no chat nem em arquivos.**

## Passo 1 — Projeto no Google Cloud (5 min)
1. Acesse https://console.cloud.google.com com a **mesma conta Google do canal Vitrin3 Inteligente**.
2. Topo da página → seletor de projeto → **Novo projeto** → nome `vitrin3-youtube` → Criar.
3. Menu → **APIs e serviços → Biblioteca** → busque **YouTube Data API v3** → **Ativar**.

## Passo 2 — Tela de consentimento OAuth (3 min)
1. **APIs e serviços → Tela de consentimento OAuth** (ou "Google Auth Platform").
2. Tipo de usuário: **Externo**. Nome do app: `Vitrin3 Publicador`. E-mail de suporte e de contato: o seu.
3. Em **Público-alvo / Usuários de teste**: adicione o seu e-mail do canal.
4. **Importante:** em **Status de publicação**, clique em **Publicar app** (colocar "Em produção"). No modo "Teste" a autorização expira em 7 dias e a automação para. Não precisa de verificação do Google para uso próprio. Na autorização aparecerá um aviso "app não verificado": é o seu próprio app.

## Passo 3 — Credencial OAuth (2 min)
1. **APIs e serviços → Credenciais → Criar credenciais → ID do cliente OAuth**.
2. Tipo: **Aplicativo da Web**. Nome: `publicador`.
3. Em **URIs de redirecionamento autorizados**, adicione exatamente:
   `https://developers.google.com/oauthplayground`
4. Criar → copie o **ID do cliente** e a **Chave secreta do cliente** (guarde só até o passo 5).

## Passo 4 — Gerar o token de atualização (3 min)
1. Abra https://developers.google.com/oauthplayground
2. Engrenagem (canto superior direito) → marque **Use your own OAuth credentials** → cole ID e Chave secreta.
3. Na caixa "Input your own scopes" (Step 1), cole:
   `https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly`
   → **Authorize APIs** → escolha a conta/canal **Vitrin3 Inteligente** → em "app não verificado", **Avançado → Acessar Vitrin3 Publicador** → Permitir.
4. Step 2 → **Exchange authorization code for tokens** → copie o **Refresh token**.

## Passo 5 — Colar no GitHub (2 min)
No repositório https://github.com/correabruno1/digital-business:
1. **Settings → Secrets and variables → Actions → aba Secrets → New repository secret**, crie 3:
   - `YT_CLIENT_ID` = ID do cliente
   - `YT_CLIENT_SECRET` = Chave secreta
   - `YT_REFRESH_TOKEN` = Refresh token
2. Na aba **Variables → New repository variable**: crie `YT_ENABLED` = `true`.
3. (Primeiro teste, recomendado) crie também a variável `YT_PRIVACY` = `private`.
4. Vá em **Actions → Publicar no YouTube → Run workflow**. Se der certo, o vídeo aparece como privado no YouTube Studio e a fila marca `publicado`.
5. Se o teste passou, **apague a variável `YT_PRIVACY`** (o padrão passa a ser público). Pronto.

Depois de feito, me avise apenas "YouTube ligado". Eu confiro a fila no próximo ciclo.

## Se algo falhar
- O erro fica gravado na coluna `erro` da fila e o orquestrador lê na rotina semanal.
- **Vídeo travado como privado** mesmo com `public`: o Google exige auditoria para projetos novos em alguns casos (documentação contraditória). Nesse caso o orquestrador avisa e abrimos o formulário de auditoria gratuito.
- Para pausar tudo: mude `YT_ENABLED` para `false`.
- Limite: a cota grátis da API permite ~6 envios/dia; usamos 1.
