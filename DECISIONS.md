# Decisões técnicas e de negócio

Formato: contexto → decisão → consequência. Novas decisões no fim.

## D-001 — Orquestrador = sessão principal (2026-12-16)
**Contexto:** subagentes do Claude Code são iniciados pela sessão principal e não chamam outros subagentes.
**Decisão:** a sessão principal (regras em `CLAUDE.md`) é o orquestrador; os 7 especialistas são subagentes em `.claude/agents/`.
**Consequência:** toda cadeia (pesquisa → revisão) é coordenada pela sessão principal, em sequência.

## D-002 — Fronteiras entre agentes para evitar sobreposição (2026-12-16)
Sobreposições encontradas na arquitetura original e como foram resolvidas:
- *Market Researcher × Affiliate Scout*: o researcher só registra **se existem** ofertas afiliadas (sinal para a nota). A análise de comissão, regras e reputação é do scout, e só depois de o nicho ser aprovado.
- *Copywriter × Content Factory*: o copywriter produz oferta, página de vendas e um **brief de mensagem**; o content-factory só transforma o brief em peças por canal. Legendas são do content-factory.
- *Quality Reviewer*: só dá parecer; não corrige. Quem criou corrige.
- *Growth Analyst*: só números reais de arquivos; sem web.

## D-003 — Permissões em duas camadas (2026-12-16)
- `tools:` de cada agente limita **quais ferramentas** ele usa (ex.: só 3 agentes acessam a web; nenhum tem Bash).
- `.claude/settings.json` limita **onde** se escreve: escrita livre em `workspace/`, `data/`, `reports/`, `logs/`, `publishing/drafts/`; pede confirmação para `publishing/approved|published`, `CLAUDE.md` e `.claude/`; bloqueia `.env`, `rm`, `curl`, `wget`, `git push --force`, `git reset --hard`, `git clean`.
- **Limitação:** o Claude Code não restringe pastas por agente; a pasta de escrita de cada agente é regra de instrução, verificada pelo quality-reviewer. Se for preciso garantia técnica, criar hook `PreToolUse` na fase de publicação.

## D-004 — Skills criadas sob demanda (2026-12-16)
**Contexto:** a proposta listava 7 skills; só uma é usada no Ciclo 1. Skills escritas antes de existir nicho e oferta seriam genéricas e reescritas depois.
**Decisão:** criar agora apenas `discover-niches`. As demais serão escritas no início da fase que as usa:
- Ciclo 2: `research-affiliate-products`, `validate-offer`, `create-content`, `quality-check`.
- Ciclo 3: `create-digital-product`.
- Ciclo 4: `weekly-report`.

## D-005 — Hook validate-publish e scripts .ps1 adiados (2026-12-16)
Não há publicação automática, então o hook não tem o que validar; a proteção agora vem das regras de permissão (D-003). Scripts do Agendador de Tarefas do Windows (`run-daily.ps1`, `run-weekly.ps1`, `backup.ps1`) serão criados no Ciclo 4, quando houver rotina comprovada para agendar. Até lá, execução manual (ver README).

## D-006 — Armazenamento em CSV/Markdown + Git (2026-12-16)
Sem banco de dados. `data/*.csv` é a fonte da verdade; Git versiona tudo, exceto segredos, logs e mídia pesada. Google Sheets só se o usuário quiser visualizar (importação manual do CSV). Migrar para SQLite se passar de ~5 mil linhas ou houver consultas complexas.

## D-007 — Modelos por agente (2026-12-16)
`sonnet` para pesquisa, oferta, produto e revisão (precisam de raciocínio); `haiku` para content-factory e growth-analyst (tarefas mais mecânicas). Ajustar se a qualidade cair. Objetivo: preservar o limite do plano Claude Pro.

## D-008 — Integrações externas: verificar antes de conectar (2026-12-16)
Nenhuma integração foi conectada. Antes de cada uma, registrar aqui: existência de API oficial, custo, requisitos de conta, limites, aprovação/auditoria do app. Pendentes de verificação: YouTube Data API (upload), TikTok Content Posting API (apps não auditados publicam só em modo privado), Instagram Graph API (exige conta profissional), Pinterest API, Hotmart API, Kiwify API. Sem automação de navegador simulando login.

## D-009 — Local do projeto no Windows (2026-12-16)
O usuário quer o projeto em **D:**. Caminho padrão: `D:\digital-business`. A sessão de criação rodou num contêiner na nuvem sem acesso ao PC; o projeto é transferido via repositório Git (ou .zip) e clonado em `D:\`. Repositório privado: `correabruno1/digital-business`, branch `main`.

## D-010 — Nicho escolhido: Finanças domésticas / sair das dívidas (2026-12-16)
**Contexto:** `/discover-niches` pontuou 13 nichos; top 3 empatado tecnicamente (7,45 / 7,30 / 7,20, confiança média). Revisão sem bloqueantes.
**Decisão do usuário:** Finanças domésticas / sair das dívidas (maior nota, demanda mais documentada — Serasa 84,6 mi inadimplentes out/2026 — e produto próprio simples: planilha/planner).
**Consequência:** Ciclo 2 liberado. Próximo: affiliate-scout. Riscos a observar: diferenciação baixa (nota 3) e regras de publicidade financeira; sem promessas de "sair das dívidas rápido". Concursos e MEI ficam como alternativas se a validação falhar.

## D-011 — Ofertas do teste do Ciclo 2 (2026-12-16)
**Decisão do usuário:** testar as três ofertas sugeridas: livro *Me Poupe!* (Amazon BR), *Curso Equilíbrio Financeiro* de Gustavo Cerbasi (Hotmart, condicional à turma aberta) e livro *Casais Inteligentes Enriquecem Juntos* (Amazon BR).
**Consequência:** brief de teste em `workspace/scripts/2026-12-16-brief-teste-ciclo2.md`; 10 peças em `publishing/drafts/` com `{{LINK_AFILIADO}}`. Links reais e comissões dependem do cadastro do usuário. Bolso Sem Dívidas fica em reserva.
**Medição:** um ID de rastreamento da Amazon por canal e links separados por canal na Hotmart (quando disponível), para comparar canais sem ferramentas pagas.

## D-012 — Peças 01–08 aprovadas para publicação (2026-12-16)
**Decisão do usuário:** aprovar as peças 01–08 do lote 1 (Ciclo 2). Movidas para `publishing/approved/` com `status: approved`.
**Condições:** publicação manual pelo usuário, após substituir `{{LINK_AFILIADO}}` pelos links reais (um ID de rastreamento por canal). Peças 09–10 permanecem em `drafts/` até a confirmação da turma aberta do curso. Após publicar, mover para `publishing/published/` com a URL do post e registrar métricas em `data/analytics/content-metrics.csv`.

## D-013 — Marca, canais, links e produção de vídeo (2026-12-16)
- **Marca:** Vitrin3 Inteligente (TikTok `@vitrin3inteligente`, YouTube `@Vitrin3Inteligente`). Paleta: verde-escuro #0F3D3E, menta #3DDC97, creme #F7F3E9, dourado #FFC857 (avisos); fonte Inter. Kit em `workspace/brand/`.
- **Links:** TikTok exige conta comercial (gratuita) ou 1.000 seguidores para link na bio. Nos Shorts, links na descrição e nos comentários não são clicáveis: usar os links do perfil do canal. Um ID de rastreamento da Amazon por canal. Amazon Associados exige 3 vendas qualificadas em 180 dias.
- **Vídeo:** cartões de texto 1080×1920 gerados por `scripts/render_cards.py` (Pillow + FFmpeg, gratuitos) a partir de `workspace/scripts/videos-*.json`. Narração gravada pelo usuário no editor do app. Vídeos pequenos (<1 MB) são versionados em `publishing/approved/video/`.
- **Acesso:** a sessão na nuvem não consegue controlar o PC Windows do usuário (recurso indisponível para a conta). Credenciais de redes sociais e da Amazon **não** são fornecidas ao Claude; publicação e cadastros seguem manuais até haver integração oficial por API/OAuth (D-008).

## D-014 — Lote 2 (peças 11–20) aprovado (2026-12-16)
**Decisão do usuário:** aprovar as peças 11–20 (TikTok/Shorts). Roteiros e vídeos movidos para `publishing/approved/` e `publishing/approved/video/`.
**Condições:** as mesmas de D-012 — publicação manual, links de `data/affiliate-offers/links.csv` pelo canal, mover para `published/` com URL e registrar métricas.

## D-015 — Produto próprio aprovado: kit "Mês no Controle" (2026-12-20)
**Contexto:** comissão de livro na Amazon (~5–10%, fonte secundária) rende ~R$ 2–4 por venda; a meta de R$ 2.000/mês exigiria 500–1.000 livros/mês. Produto próprio a R$ 27–37 exige ~70–100 vendas/mês.
**Decisão do usuário:** criar o produto próprio agora (Ciclo 3): planilha de organização do mês + guia prático para quem está com orçamento apertado/dívidas, vendido na Kiwify. Livros da Amazon seguem como complemento.
**Pendências do usuário:** criar conta na Kiwify (exige dados pessoais) e aprovar o **preço** (regra mantida: preço só com aprovação).

## D-016 — Operação autônoma com aprovação automática (2026-12-20)
**Decisão do usuário:** a operação deve rodar sem interação humana no dia a dia.
**Nova regra de publicação:** conteúdo que o `quality-reviewer` marcar **APROVADO PARA REVISÃO HUMANA sem bloqueantes** (após no máximo 1 retrabalho) passa automaticamente para `publishing/approved/` e entra na fila de publicação. Peças com bloqueante vão para `publishing/failed/` com o motivo. O usuário recebe um resumo semanal em `reports/weekly/`.
**Continua exigindo o usuário:** credenciais/autorizações (uma vez), compras/ferramentas pagas, definição/alteração de preço, mensagens em nome do usuário, cadastro em plataformas.
**Publicação automática:** apenas por API oficial (YouTube Data API via OAuth do dono do canal). TikTok segue em agendamento manual em lote até a auditoria da Content Posting API (apps não auditados só publicam como privado).

## D-017 — Preço do Mês no Controle: R$ 29,90 (2026-12-21)
**Decisão do usuário:** preço de lançamento R$ 29,90 (faixa analisada R$ 27–37, `oferta.md`).
**Conta (HIPÓTESE de taxa, fonte secundária — conferir no painel Kiwify):** 8,99% + R$ 2,49 → ~R$ 24,72 líquidos por venda → ~81 vendas/mês para R$ 2.000.
**Mudanças de preço** (testes R$ 24,90 / R$ 34,90) só com nova aprovação explícita.

## D-018 — Modelo de voz versionado no repositório (2026-12-21)
**Contexto:** o primeiro ciclo semanal agendado (2026-12-20) falhou no setup: o Hugging Face redirecionou o download da voz para um CDN não liberado (`us.gcp.cdn.hf.co`), e o script de setup abortou a sessão.
**Decisão:** guardar `pt_BR-faber-medium.onnx` (~63 MB, licença do modelo Piper/rhasspy) em `assets/voices/`; `render_cards.py` usa esse arquivo por padrão. O setup do ambiente só instala `piper-tts` e nunca bloqueia a sessão. Sem voz, os vídeos saem sem narração e o relatório registra isso.
