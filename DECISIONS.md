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

## D-014 — Lote 2 (14 vídeos) e pesquisa de produto próprio barato (2026-12-16)
**Contexto:** 2 vídeos do lote 1 publicados (TikTok 01, Shorts 04). Usuário quer volume já e caminho para faturar. TikTok comercial (registro de CNPJ) em análise.
**Decisão do usuário:** produzir o lote 2 com 14 vídeos curtos (TikTok + Shorts, reaproveitados nos dois canais) e, em paralelo, levantar 3 ideias de produto próprio barato para escolha.
**Regras:** lote 2 segue o brief `workspace/scripts/2026-12-16-brief-lote2.md` e as regras de mensagem do lote 1; vídeos gerados por `scripts/render_cards.py` + narração sintética (`workspace/scripts/narrar_videos.py`). Nada publicado sem aprovação do lote. Produto próprio: só pesquisa de oportunidade agora; criação só após o usuário aprovar ideia e preço (regra 7).
**Publicação:** agendamento nativo (YouTube Studio / TikTok Studio) pelo usuário; automação por API adiada até auditorias (D-008).

## D-015 — Lote 2 aprovado para publicação (2026-12-16)
**Decisão do usuário:** aprovar as 14 peças do lote 2 (revisão sem bloqueantes; ajustes em 07, 08, 14 aplicados). Movidas para `publishing/approved/` com `status: approved`. Vídeos narrados em `workspace/media/narrado/l2-*-narrado.mp4`. Publicação manual/agendamento nativo pelo usuário seguindo `publishing/KIT-POSTAGEM-LOTE2.md`. No YouTube, "link na bio" da fala vale como "link no perfil do canal" (descrição explica).

## D-016 — Produto próprio: kit de negociação de dívidas, R$ 24,90 (2026-12-16)
**Contexto:** pesquisa `workspace/research/2026-12-16-ideias-produto-proprio.md` (confiança média-baixa; vendas de concorrentes e volume de busca indisponíveis).
**Decisão do usuário:** criar a ideia A — Kit "Negocie sua dívida sem cair em golpe" (PDF com modelos de mensagem ao credor, checklist antigolpe, planilha simuladora de proposta) com a planilha mensal "Contas em dia" (ideia B) como bônus. Preço de teste: **R$ 24,90**.
**Regras:** sem promessa de desconto, prazo ou "limpar nome"; indicar canais oficiais de negociação de forma genérica e com fonte; ferramentas gratuitas (Google Docs/Sheets, PDF). Plataforma de venda (Kiwify/Hotmart/Eduzz) a definir com o usuário após conferir taxas; cadastro feito pelo usuário. Próximos: product-creator → quality-reviewer → copywriter (página de vendas) → aprovação.

## D-017 — Vender o kit nas 3 plataformas (2026-12-16)
**Decisão do usuário:** contas criadas na Eduzz, Kiwify e Hotmart (nome Vitrin3 Inteligente) e venda nas três.
**Como:** mesmo produto e preço (R$ 24,90) nas três; cada checkout associado a um canal para medir origem da venda (Eduzz → TikTok, Kiwify → YouTube, Hotmart → reserva/afiliados). Afiliados desligados até as primeiras vendas. Autor "Vitrin3 Inteligente". Entrega: zip com PDF + 2 .xlsx. Ficha: `workspace/sales-pages/kit-negociacao-dividas/CADASTRO-PLATAFORMAS.md`.

## D-018 — Kit à venda: links de checkout por canal (2026-12-16)
**Contexto:** produto ativo na Kiwify e na Eduzz; compra de teste feita pelo usuário nas duas (entrega OK: PDF + 2 xlsx). Hotmart em aprovação.
**Decisão:** Kiwify (https://pay.kiwify.com.br/bO7zGNI) → links do canal YouTube e descrições dos Shorts; Eduzz (https://chk.eduzz.com/Q9N2AEGB01) → bio do TikTok após aprovação do registro comercial; Hotmart → reserva. Registro em `data/affiliate-offers/links.csv`.
**Consequência:** divulgação do kit começa pelo YouTube; vídeos de divulgação entram em produção (create-content), com revisão e aprovação antes de publicar.

## D-019 — Lote 3 (divulgação do kit) aprovado (2026-12-16)
**Decisão do usuário:** aprovar os 6 vídeos l3-01..06 (revisão: aprovado com ajustes, aplicados).
**Calendário:** segundo post do dia às 12h em 18, 22, 24, 26, 28 e 31/12, fora dos dias de livro do lote 2 e sem dias seguidos de kit. YouTube já pode agendar (link Kiwify); TikTok só após aprovação do registro comercial (bio com link Eduzz). Kit: `publishing/KIT-POSTAGEM-LOTE3.md`.

## D-020 — Narração com voz ElevenLabs "Mario" pt-BR (2026-12-21)
**Decisão do usuário:** trocar a voz sintética do Windows pela voz ElevenLabs `YU8EsJtXFMyKMxYtheDk` (conta do usuário). Preferência: API; se a voz não estiver liberada na API do plano, gerar pela interface (Minhas vozes).
**Como:** `workspace/scripts/narrar_videos.py` usa ElevenLabs (`eleven_multilingual_v2`) quando `ELEVENLABS_API_KEY` está no `.env` (o usuário preenche; agentes não leem). Áudios em cache em `workspace/media/narrado/_cache_eleven/` para não gastar créditos duas vezes. Sem chave, volta para a voz do Windows (`--voz windows` força).
**Pendente:** usuário colocar a chave no `.env`; conferir créditos do plano antes de renarrar os 26 vídeos.

## D-021 — 3 vídeos de conversão por dia (2026-12-21)
**Decisão do usuário:** postar 3 vídeos/dia focados em venda do kit, com 3 ângulos diferentes (manhã/tarde/noite) e empilhamento de gatilhos mentais.
**Como:** grade 09h (dor) / 15h (prova/objeção) / 20h (oferta), baseada em estudos citados em `workspace/research/2026-12-21-horarios-postagem.md` (HIPÓTESE até ter dados próprios). Gatilhos só verdadeiros: sem escassez/urgência falsa, sem prova social inventada, sem promessa de resultado (brief `workspace/briefs/2026-12-21-lote4-conversao-3x-dia.md`).
**Consequência:** lote 4 (15 vídeos, 5 dias) em produção → quality-reviewer → aprovação do usuário → agendamento. Lote 2 (educativo/livros) sai da grade principal.

## D-022 — Vídeos com fundo cartoon gerado em código, sem CapCut (2026-12-21)
**Decisão do usuário:** focar na automação via FFmpeg (já usada) em vez do CapCut, com o novo estilo de referência: cartoon 2D/stickman/objetos sendo destruídos. Motivo: o CapCut não tem API oficial de edição (só drafts por projeto de terceiros, exportação frágil).
**Como:** `scripts/render_cartoon.py` desenha o fundo animado (Pillow, 100% original, sem clipes de terceiros), põe o texto do cartão por cima, reaproveita a narração de `narrar_videos.py` e salva em `workspace/media/cartoon/<id>.mp4`. Cartão dura max(spec, fala+0,5s). Padrão: voz Windows (`--voz eleven` gasta créditos).
**Pendente:** usuário avaliar o protótipo `l4-01-manha-folha-dividas` contra as referências antes de renderizar os outros 14.

## D-023 — Prompt "roteirista de histórias de conversão" no content-factory (2026-12-21)
**Decisão do usuário:** o agente que escreve os vídeos passa a seguir o prompt de histórias (arco gancho→identificação→erro→virada→resolução→ponte→pergunta; 5 Shorts + 1 vídeo longo "Dia 1 ao Dia 90"). O fundo do vídeo deve combinar com o tema da história.
**Como:** adicionado "MODO HISTÓRIA" em `.claude/agents/content-factory.md`, com as regras do usuário (sem promessa, sem depoimento falso, sem marca real, aviso educativo só em texto) + as do projeto. Preço no prompt era `[PREÇO]`: usei R$ 24,90 (lote 4). Mantive o modelo haiku.
**Pendente:** `render_cartoon.py` passar a escolher o cenário pela cena-tag (hoje usa torre/bola/pulo/dominó genéricos).

## D-024 — Voz Mário (ElevenLabs) gerada pela interface + Remotion instalado em teste (2026-12-21)
**Decisão do usuário:** usar a voz Mário (pt-BR) do ElevenLabs, via Chrome logado, no Short de história; instalar plugin de edição (Remotion).
**Como:** sem `ELEVENLABS_API_KEY` no `.env`, cada fala foi gerada na interface (modelo Multilingual v2, 1 crédito/caractere) e importada para o cache com `scripts/importar_eleven.py`; `render_historia.py --voz eleven` usa o cache. Remotion 4.0.551 em `video-remotion/` (isolado; ainda não ligado ao pipeline).
**Atenção:** (1) o modelo Eleven v4 gastou ~1.050 créditos em 50 caracteres; não usar. (2) A conta aparece como "Plano Free": confirmar os termos de uso comercial/atribuição do plano antes de publicar com essa voz. (3) Licença do Remotion: gratuita para indivíduos e empresas de até 3 pessoas, conforme o site; conferir antes de uso comercial.

## D-025 — Short v2: 4 vozes pela interface do ElevenLabs e renderizador v2 (2026-12-21)
- Contexto: o prompt do diretor pede 4 vozes e 12 cenas. A API não libera a voz Mário (biblioteca) no plano Free (402).
- Decisão: gerar as falas pela interface (Mário, Bruno, Luciana Cadar), processar o pensamento e a mãe em código, e renderizar com `render_historia2.py`.
- Consequência: 15 downloads manuais por vídeo. Plano pago só com aprovação do usuário.

## D-026 — v2 "23h47" aprovado como vídeo de referência (2026-12-21)
- Decisão do usuário: esta versão é o padrão da série; os 3 vídeos do dia seguem o mesmo molde (história em 2ª pessoa, contadores, 4 vozes, legendas palavra por palavra, cenário do tema).
- Aprovação sem passagem pelo quality-reviewer, a pedido do usuário. Publicação segue manual; este chat só cuida de vídeo e copy.

## D-027 — Agente `publisher` só para agendar (2026-12-21)
- Decisão do usuário: um agente específico agenda os vídeos que a sessão de vídeos produz; o usuário não agenda mais.
- Como: `.claude/agents/publisher.md` (sonnet, Chrome). Contrato: mp4 + ficha `.md` em `publishing/approved/` com `status: approved`, `agendar: sim`, `plataformas`, `data_hora`. Ele confere a conta (@Vitrin3Inteligente / TikTok Vitrin3), agenda, registra em `data/publishing/agenda.csv` e move para `published/`.
- Limites: não digita senha/código, não aceita termos, não paga, não edita conteúdo. Conta errada ou login → para e avisa.

## D-028 — Canal novo do YouTube na conta vitrin3inteligente@gmail.com (2026-12-21)
- Contexto: o @Vitrin3Inteligente (Short de 16/12) está numa conta Google a que o usuário perdeu o acesso; a conta vitrin3inteligente@gmail.com não tinha canal.
- Decisão do usuário: centralizar nesse e-mail. Criado o canal "Vitrin3 Inteligente" @Vitrin3InteligenteBR (UCBsXllTtixD0uAzJEQAHO6w) com foto, banner, descrição e link do kit (Kiwify). TikTok: a conta usada é @vitrin3inteligente1 (a antiga @vitrin3inteligente ficou na conta pessoal do usuário); o post de 21/12 na correabruno1 foi engano e fica como está.
- Upload pelo Chrome tem limite de 10 MB: o publisher envia uma cópia comprimida em `workspace/media/upload/`.

## D-029 — Vídeos 2 e 3 no molde do 23h47 (2026-12-21)
- Decisão: novos cenários e vozes em `scripts/render_historia3.py` (reusa o v2). Vídeo 2 "ligação no caixa" e vídeo 3 "acordo que não coube", com vozes Mariana, Bruno, Luciana Cadar e Mário (geradas pela interface do ElevenLabs).
- Desvio da regra "narrar sempre com o Mário": o roteiro do vídeo 2 pede narradora feminina; o vídeo 3 usa o Mário. Usuário aceitou a Mariana por enquanto (2026-12-21) e permaneceremos no plano Free; decide se os créditos acabarem.
- Renders a 1,1x ficaram com 71,1 s e 69,5 s (alvo 55–60 s); usuário aceitou passar de 60 s por pouco. Fichas em publishing/drafts/. Nada em approved/.
- Aprovação dos vídeos 2 e 3 pelo usuário em 2026-12-21 (sem quality-reviewer), conforme D-028.

## D-029 — Regra: sem chiado no fundo dos vídeos (2026-12-21)
- Pedido do usuário: o vídeo 2 teve chiado em algumas partes; evitar nos próximos.
- Decisão: ambientes feitos de ruído (mercado, abafado, rua, ventilador) ficam desligados por padrão em `render_historia2.py` (env `RUIDO_AMBIENTE=1` reproduz os renders antigos). Efeitos "carro" e "pagina" trocados por sons tonais. Vídeos 2 e 3 já aprovados NÃO foram re-renderizados.
- Aviso: o vídeo 3 também usa o ambiente "rua" (ruído) nas cenas da notificação e da varanda; a versão limpa não foi gerada.

## D-030 — Playbook de copy e agente `roteirista-historias` (2026-12-22)
**Pedido do usuário:** este chat cuida só de roteiro e copy; outro agente renderiza e publica.
**Como:** `knowledge/copy/PLAYBOOK.md` resume, com palavras próprias e fonte por item, os PDFs, o HOOKS.docx e o áudio (transcrito localmente, sem serviço externo); o que contraria o CLAUDE.md ficou em "Não usar". `.claude/agents/roteirista-historias.md` (sonnet) lê o playbook, segue o molde dos 3 roteiros publicados e entrega ficha + JSON em `publishing/drafts/` e `workspace/scripts/`. `.gitignore` passa a excluir `.docx` e `.ogg` de `knowledge/copy/`.
**Consequência:** o `content-factory` continua valendo para as demais peças; histórias da grade diária passam ao roteirista.

## D-031 — Variar os roteiros de verdade; identidade visual em aberto (2026-12-22)
**Contexto:** o áudio recebido pelo usuário aconselha estética e personagem próprios para o canal não parecer conteúdo repetitivo. A política oficial do YouTube não monetiza conteúdo em molde ou pouco variado, inclusive narrativas em série (https://support.google.com/youtube/answer/1311392, acesso 2026-12-22).
**Como:** cada roteiro muda pelo menos três elementos em relação aos dois anteriores (PLAYBOOK §8).
**Pendente do usuário:** manter o estilo de referência (D-026) ou trocar por nova identidade (ex.: apresentador + cachorro), que exige cenas novas em código.

## D-032 — Kit v2 (PDF novo) nas 3 plataformas (2026-12-22)
- Decisão do usuário: trocar o produto pelo PDF novo (`workspace/products/Kit-Negocie-Sem-Golpe-novo.pdf`, 33 p.) na Kiwify, Eduzz e Hotmart, e corrigir o que estivesse errado.
- Correções aprovadas: tirado da p. 28 o item 3 com o texto provisório "[LINK DA CÓPIA NO GOOGLE PLANILHAS]"; na área de membros da Kiwify, excluídos os 2 módulos de exemplo da plataforma ("Configurando as Aulas", com a aula "Primeiros Passos" de texto "Aula template", e "Organizando o Conteúdo", vazio).
- Entrega nas 3: `Kit-Negocie-Sem-Golpe.pdf` + `Planilha-Contas-em-Dia-e-Simulador.xlsx` (5 abas; a mesma planilha vem anexada ao PDF). Saíram o guia antigo e as 2 planilhas antigas (Simulador-de-Proposta e Bonus-Contas-em-Dia). Arquivos em `workspace/products/kit-novo-corrigido/`.
- Hotmart: produto aprovado, com "Vendas ativas" (ID 9294795).
- Consequência: falta compra de teste para conferir a entrega nova. A descrição das plataformas ("guia + planilha simuladora + bônus Contas em dia") continua válida, porque a planilha nova junta as duas.

## D-033 — Série da Rafa vira a base dos roteiros diários (2026-12-22)
- Decisão do usuário: usar sem alteração os 3 roteiros dele de 22/12 e, a partir de 23/12, criar os diários tomando-os como base. Guardados em `workspace/scripts/serie-rafa/`; fichas em `publishing/drafts/`.
- Grade: 7h–8h Rafa Responde, 12h–13h Mensagem Pronta, 19h–21h Pra Onde Foi Meu Salário? (substitui 09h/15h/20h). Estética massinha/stop motion, elenco fixo, 4 hashtags. Resolve a identidade visual em aberto da D-031.
- Consequência: o renderizador atual não faz massinha; a produção precisa de outro método. Nenhuma ferramenta paga sem aprovação.

## D-034 — Agente `video-editor` para renderizar (2026-12-22)
- Pedido do usuário: um agente só para transformar o roteiro em MP4. Como: `.claude/agents/video-editor.md` (sonnet). Não escreve, não aprova, não publica.

## D-035 — Série da Rafa em massinha 2D e voz gratuita (2026-12-22)
- Pedido do usuário: custo zero; produzir os três na ordem e entregar ao publisher. Como: `scripts/serie_rafa.py`, voz Kokoro (Apache 2.0, https://huggingface.co/hexgrad/Kokoro-82M, acesso 2026-12-22).
- A voz substituiria o Mário (ElevenLabs Free não tem licença comercial). Só vale depois de o usuário ouvir e aprovar.

## D-036 — A main do GitHub segue a linha atual (2026-12-22)
- Decisão do usuário: "só quero atualizar ali do jeito que tá… é seguir essa linha mesmo". A main do GitHub tinha 11 commits de outra linha (16 a 21/12: produto Mês no Controle, publicação automática no YouTube por GitHub Actions, aprovação automática D-015 a D-018).
- Como: merge com a estratégia "ours" (sem force push). Os commits remotos ficam no histórico do Git, mas os arquivos deles saíram da main, inclusive `.github/workflows/youtube-publish.yml`. Para consultar: `git show a55efc5`.
- Vale a linha atual: Kit Negocie Sem Golpe, série da Rafa, aprovação do usuário antes de publicar, publicação pelo agente `publisher` no Chrome.
- Repositório vai ficar privado; o usuário vai adicionar outro desenvolvedor depois.
