# Relatório de revisão audiovisual e técnica — Guardiões da Saúde

**Projeto de extensão UFPI / LASD — As Aventuras dos Guardiões da Saúde**  
**Data:** 31/12/2026 · **Versão:** 1.1 (auditoria visual dos 60 vídeos concluída)  
**Base analisada:** `development`, commit `0a5e371a4f8563eea70a690bd4228e460b1df6e1`  
**Branch de correções:** `fix/auditoria-visual-midias` (sem merge/deploy)  
**Plano:** [Plano de execução](https://github.com/cleiltonrodriguesofc/gibi_project/blob/main/plano_projeto/plano_txt.txt); [constituição do projeto e cartilha](https://github.com/cleiltonrodriguesofc/gibi_project/tree/main/plano_projeto).

## 1. Objetivo, escopo e parecer

A revisão solicitada pela coordenação antecede a expansão para os capítulos restantes. Avalia a consistência visual das ilustrações e dos vídeos, correspondência entre imagem, animação e mensagem, legibilidade, integridade dos personagens, continuidade, segurança pedagógica, interface e aderência ao plano. A recomendação é **não avançar na produção dos próximos capítulos nem publicar a revisão antes de resolver os itens P0/P1, obter validação técnico-pedagógica e realizar testes reais com usuários**.

- Inventário completo de 60 PNG/JPEG e 60 MP4 nos capítulos disponíveis 1–8. Todas as 60 ilustrações foram examinadas visualmente. Todos os 60 vídeos foram baixados, conferidos por tamanho e hash Git contra a árvore do repositório (assim como as 60 imagens), e examinados por seis amostras distribuídas ao longo de cada clipe (aprox. 0%, 18%, 38%, 58%, 78%, 96%); também houve inspeção a 1 fps do C3.1. Isso é triagem visual temporal, **não** reprodução integral quadro a quadro ou avaliação completa de voz. A amostragem pode não capturar distorções breves.
- Todos os 60 vídeos contêm stream de áudio: 48 apresentam resolução 1280×720, oito 1168×768 e quatro 1072×848. 57 duram cerca de 10 s, C6.5 cerca de 8 s e C1.1/C2.2 cerca de 6 s. Os 12 arquivos maiores têm uma segunda stream de vídeo registrada pelo ffprobe; revisar necessidade na futura otimização. Presença de áudio não comprova diálogo, locutor, sincronização ou dicção corretos. A auditoria completa de áudio/lábios permanece pendente.
- A análise é de qualidade visual e implementação, não substitui a avaliação clínica dos docentes da área de saúde. Não validar automaticamente um procedimento porque a animação é agradável.
- Escala: **P0** = bloqueio pedagógico/segurança ou incoerência crítica; **P1** = regenerar/corrigir antes da próxima apresentação; **P2** = ajustes de legibilidade/continuidade, pode aproveitar após conferência; **P3** = sem problema importante evidente nas amostras, ainda sujeito a validação. Códigos Cx.y designam capítulo x, cena y.

## 2. Progresso em relação ao plano de execução

| Requisito | Situação observada no repositório |
|---|---|
| 16 capítulos | 8 publicados no índice de development (50%); capítulos 9–16 indisponíveis; C11 tem roteiro e quiz, mas referências de ilustrações não estão na árvore. |
| MVP previsto 1, 2 e 11 | C1 e C2 disponíveis, C11 indisponível: desvio da seleção original. C3–8 adiantados. |
| Identidade cartoon 2D nordestino | Ambiente consistente em geral, mas variação de roupas, proporções, estilo, cor e acessórios dos personagens. |
| Narrativa em quadrinhos + animação | Há 60 cenas, com MP4 em vez de animações Lottie por procedimento. Contagens: 8,8,9,9,9,9,5,3. O plano previa 6–10 quadros e a diretriz atual 4–6 cenas; reconciliar cenas versus subquadros no storyboard. |
| Quiz e gamificação | JSON com 3 perguntas para cada C1–8 e C11 (27 no total); templates, router de quiz, progressos, conquistas e testes presentes. Validar funcionamento em execução e consistência com roteiro aprovado. |
| Explicação didática e animação | Texto existe para C1–8; campo Lottie referencia arquivos ausentes para C1, C2, C5, C11; nenhum diretório static/animations na árvore. |
| Acessibilidade | TTS da explicação, contraste e fonte no template base; capítulo esconde o header e os controles; texto dos balões incorporado às imagens. C1–3 têm campo texto vazio ou incompleto. Legendas/transcrição integral, leitores de tela, contraste e zoom no leitor pendentes. |
| Geolocalização | Rota, mapa e dados de unidades de saúde presentes; testar geolocalização, telefones e atualização dos dados com a equipe. |
| Responsividade | CSS prevê coluna abaixo de 768 px; reprodução anterior dependia de hover, inadequada no celular. Correção em branch de revisão. |
| Produção | render.yaml aponta serviço guardioes-da-saude, Docker, SQLite. RULES.md informa deploy automático a partir de main. A main observada (9b17657) tem apenas estrutura inicial e plano, sem as mídias da development; não foi confirmado qual commit o Render está executando. |
| Testes e aprovação | Testes existentes no repo não equivalem a evidências de testes com crianças, revisão docente, Safari/tablet ou aprovação formal. Registrar atas, checklist de aceite e responsáveis. |

## 3. Achados transversais e ação

| Código | Prioridade | Problema | Correção e critério de aceite |
|---|---|---|---|
| VIS-01 | P1 | `object-fit: fill` força vídeos com proporção diferente da imagem de referência a ocupar todo o quadro: pessoas podem ficar achatadas ou alongadas. Dos 60 vídeos, 48 são 16:9. 51 de 60 imagens não são 16:9 (37 de 1536×1024, 14 de 1402×1122; 9 de 1402×788). | Usar `contain`, preservar proporção da imagem, aceitar barras neutras. Comparar lado a lado no celular e desktop; nunca recortar balões. |
| VIS-02 | P1 | IA reinterpreta o quadro, faz cortes, duplica figuras, altera roupa e cenário, troca posição de objetos. | Regenerar a partir do quadro original com câmera fixa; contagem constante dos personagens, sem morph, sem entradas/saídas não previstas. |
| VIS-03 | P1 | Texto de balões aparece/desaparece ou muda; placas viram texto sem sentido; algumas artes já vêm recortadas. | Texto fixo, revisado a partir do roteiro; preferir balões sobrepostos na pós-produção ou quadro imóvel legível. Não pedir ao gerador para reescrever texto. |
| VIS-04 | P1 | Acidentes são reencenados com gestos, mudanças de gravidade, reação facial incompatível e risco de ensinar algo incorreto. | Cena estática pós-evento, movimentos de respiração/olhar apenas; procedimento em subquadros separados e aprovados por docente. |
| VIS-05 | P1 | João, Maria, Padre Cícero e Caramelo variam entre cenas: vestido (amarelo/floral, creme, azul, roxo), chapéu e batina, rosto, laço, colar, raça/tamanho do cão. | Bíblia visual com imagens frente/lado/perfil e paleta; aprovar variantes de roupas por capítulo, preservar dentro dele. Dona Raimunda também deve ter referência própria. |
| VIS-06 | P1 | Muitos balões em meio quadro no celular; texto e avisos já embutidos em PNG/JPEG. | Fonte maior, uma mensagem por subquadro, sem texto encostando na borda; transcrição HTML acessível. |
| UX-01 | P1 | Vídeos tocavam por hover após 1,5 s, loop infinito e áudio que reiniciava. Não há controle confiável no toque. | Botão explícito Assistir/Parar por cena, reprodução única, retorno à imagem ao terminar, parada ao sair de tela/aba, teclado e foco visível. |
| UX-02 | P2 | Botão mapa sobreposto podia cobrir quadro/controle; bloco Lottie inexistente gera vazio. | Link fora da arte; não renderizar bloco sem arquivo existente, explicação ocupa largura. |
| UX-03 | P1 | Header global oculto no capítulo elimina acesso aos controles; campo alt genérico e sem legenda. | Restaurar controles compactos e acessíveis no leitor; descrição objetiva e transcrição completa respeitando quem fala; revisar WCAG em dispositivos. |
| PED-01 | P0 | Algumas cenas demonstram ações de primeiros socorros com anatomia/clínica imprecisa ou sequência contraditória; especialmente C5.7/C5.8, C3.7, C8.3. | Profissional da saúde valida roteiro escrito + quadro + sequência animada + quiz. Nenhuma substituição de modalidade de atendimento ou tempo de intervenção sem validação. |
| PED-02 | P0 | C4 aplica cuidados de ferida humana a um cão sem distinção clara de assistência veterinária; C6 cão agressor e Caramelo voltam a interagir. | Definir objetivo humano/animal com coordenação; diferenciar proteção do animal e assistência de saúde; não simular manobras de forma ambígua. |
| NAR-01 | P1 | C1.3 é painel da UBS/SUS, desvia da introdução e repete C2. Campo personagem indica Caramelo, imagem mostra orientação de Dona Raimunda. | Voltar ao roteiro de apresentação; transferir ou reaproveitar arte apenas após conciliar com C2 e referências. |
| NAR-02 | P2 | C2.6 usa infográfico com palavras alteradas durante vídeo; C3.2 vídeo abre com arte C3.1, não com imagem correspondente. | Conferir primeira imagem de cada clipe e correspondência com JSON; cortes proibidos em cenas instrutivas. |
| TEC-01 | P2 | 492,93 MB de mídias (323,33 MB MP4 + 169,60 MB imagens). Capítulos 1–2 concentram 211,11 MB de vídeo. | Fase posterior: compressão controlada, CDN/object storage, metadados no banco, URLs versionadas, cache; medir primeira pintura e consumo de banda. Não guardar binários diretamente em SQL sem justificativa. |
| TEC-02 | P1 | Main e development divergentes. Rota aceita URL de capítulo marcado indisponível (9–16), expondo telas vazias/refs ausentes. | Proteger acesso aos capítulos incompletos, testar fluxo de publicação e coordenar release. Não alterar produção sem aprovação. |
| TEC-03 | P2 | Dependências CDN (Tailwind, Alpine, Lottie, Google Fonts); SQLite no Render pode não persistir se disco efêmero. | Validar em conexão instável, persistência/disco e carregamento real. Banco e infraestrutura fora do escopo imediato. |
| AUD-01 | P1 | Voz não confirmada por escuta integral; trocas de locutor e sotaque são possíveis. | Escutar todos os clipes com roteiro, checar locutor, lip sync, pronúncia, nível, ausência de áudio sobreposto e legenda correspondente. |

## 4. Registro cena por cena

Os horários são aproximados, relativos ao começo de cada vídeo. Para cada cena, consultar arquivo `static/cenas/capitulo_X/vid_cena_Y.mp4` e a imagem indicada no JSON `data/capitulos.json`. Não foi emitido aceite final nem recomendação de publicação para nenhuma cena.

### Capítulo 1 — Bem-vindos à Vila Esperança! (8 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 1.1 | P2; abertura visualmente agradável, movimento panorâmico contínuo; narração visual desaparece após ~1,1 s e placa sai do enquadramento. | Preservar cartela de abertura por tempo suficiente; conferir leitura e voz. |
| 1.2 | P1; cão tropeça/rola em ~3,8–5,8 s; pedra muda de contexto, cão muda de pose e aparência; placa fica fora do quadro. | Regenerar com corrida curta controlada ou somente movimento sutil; sem inventar acidente do Caramelo. |
| 1.3 | P1; abre com quadrinho inteiro da UBS/SUS, aos ~3,8 s muda para Maria lendo um livro, ~7,8 s transição fantasma e ~9,6 s edifício moderno; incoerência com referência e apresentação. | Corrigir arte/roteiro do capítulo antes do vídeo; evitar dissolução que mistura personagens. |
| 1.4 | P1; em ~3,8 s João se desequilibra novamente, ~5,8 s aparece inclinado quase horizontalmente, pés suspensos; balões surgem e somem. | Refazer como quadro pós-tropeço, pés apoiados e movimento contido; não recriar a queda. |
| 1.5 | P2; elenco permanece reconhecível, mas balão desaparece após 1,8 s, personagens mudam posição. | Aproveitável visualmente após conferir fala e manter texto legível. |
| 1.6 | P1; todos os balões e ícones educativos somem já em ~1,8 s, restando longa conversa sem informação visual. | Preservar o conteúdo didático ou sobreposição de texto estável; microgestos com câmera fixa. |
| 1.7 | P1; faixas e redemoinhos grandes atravessam os rostos (~1,8 e 5,8 s), chapéu de João desaparece e balões piscam; título inferior fica parcialmente oculto. | Suavizar efeitos, manter chapéu e título; evitar movimento excessivo. |
| 1.8 | P2; título e balões desaparecem aos ~1,8 s; zoom para trás até ~7,8 s; título volta sobre fundo desfocado em ~9,6 s. | Fixar título e mensagens em imagem legível; não interromper leitura; encerrar com quadro estável. |

### Capítulo 2 — Onde Procurar Ajuda? (8 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 2.1 | P2; João, Maria e o cão reconhecíveis; balões desaparecem em ~1,8 s e ~9,6 s câmera muda para barraca de rapadura, cortando Maria. | Manter composição inicial, movimento discreto e texto fixo. |
| 2.2 | P1; recria queda de João, Caramelo rola junto e fica quase sob as pernas de João (~1,1–2,3 s); Maria muda de expressão; balões trocam de posição/tempo. | Refazer como cena pós-queda, cão distante e reação coerente; sem simular impacto. |
| 2.3 | P2; 0–9,6 s alterna planos e perde balões; João termina alegre apesar do ferimento. | Preservar ferimento, emoção e enquadramento; texto fixo. |
| 2.4 | P1; 0 s e ~9,6 s dois cães caramelos; ~5,8 s transição fantasma de Maria. | Regenerar com a imagem original, uma Maria, um Caramelo e um padre; câmera fixa. |
| 2.5 | P2; estrutura do mapa e placas em geral preservadas, mas balões somem a ~1,8 s, Padre deixa de apontar e câmera se afasta, reduzindo legibilidade. | Preferir mapa/placas estáticos; manter escrita UBS/UPA/Hospital e link de mapa fora do quadro. |
| 2.6 | P1; ~1,8–5,8 s infográfico perde/escreve palavras incorretas, enquadramento elimina partes. | Regenerar sem alterar letras; usar infográfico estático separado. |
| 2.7 | P2/P1; cartões mudam e mostram conteúdo diferente entre 1,8 e 5,8 s. | Separar os três exemplos, fixar legendas e validar correspondência com quiz. |
| 2.8 | P1; região de mapa e resumo inferior saem do enquadramento e desaparecem entre ~1,8–3,8 s; título desvanece ~7,8 s. | Usar mapa e resumo estáticos, não remover conteúdo educativo no vídeo final. |

### Capítulo 3 — O Mistério da Queimadura (9 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 3.1 | P2; 0 s estático, 1–6 s muda estilo, vestido, posição e enquadramento; balões somem. | Usar movimento leve e manter o vestido/arte de referência. |
| 3.2 | P1; vídeo começa com imagem de 3.1 (0–1,8 s), recria acidente e João pula (~5,8 s). | Refazer a partir de cen_2.png, após acidente, gesto contido. |
| 3.3 | P2/PED; receitas caseiras em 1,8–5,8 s, reprovação demorada. | Deixar reprovação explícita no quadro e áudio; sem testar receitas. |
| 3.4 | P1; arte tem balões e cabeça de Padre no limite superior; ~5,8–9,6 s Maria desaparece em alguns planos. | Refazer arte com margens e manter os quatro personagens presentes. |
| 3.5 | P1/PED; arte 16:9 tem texto cortado em cima; 3,8 s close de Maria, depois João volta à água, lesão pouco constante. | Corrigir texto e enquadramento; rever representação da área afetada com equipe. |
| 3.6 | P1; arte JPEG com topo/rodapé cortados; placas inicialmente vazias (~1,8 s) e depois recriadas. | Recriar arte legível e animar apenas personagens, sem redesenhar placas. |
| 3.7 | P0; ~3,8 s cartão de pasta de dente tem faixa verde escrita “GELO?”; ~5,8 s outra placa. Imagem original tem 2,2, numeração repetida. | Revisar conteúdo e arte antes de animar; placas e marcações fixas; validar quiz. |
| 3.8 | P1; 0 s cão sob um balde; 1,8 s balde permanece na cabeça e depois desaparece; muda design do cão. | Humor sem confundir cuidado com banho; manter posições, prever fim seguro. |
| 3.9 | P2; 7,8 s título e 9,6 s fade quase preto; cartilha informativa some. | Encerrar com imagem estável e título legível; evitar fade interrompendo leitura. |

### Capítulo 4 — O Corte do Caramelo (9 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 4.1 | P2; corte para faca em 1,8 s e João/Maria passam de posição; cão sai no final. | Enquadramento fixo, sem ênfase dramática no objeto cortante. |
| 4.2 | P1/PED; reconstitui acidente, cão correndo em 1,8 s; ferimento/posição da pata variam no clipe. | Cena pós-evento; sem reanimar impacto; manter a pata afetada e atenção ao animal. |
| 4.3 | P1; pano sujo some, corte para pata com sangramento (~7,8 s); pata ferida varia da imagem anterior. | Fixar lado da lesão, reduzir exposição de sangue, diferenciar orientação. |
| 4.4 | P1/PED; balão de 5,8 s com frase distorcida; objetos e remédios mudam. | Revisar arte e marcações, evitar que sugestões incorretas fiquem sem contraponto. |
| 4.5 | P2; Padre se inclina e toca a pata; troca de plano e posição. | Manter anatomia, pedir adulto; validação da abordagem veterinária. |
| 4.6 | P1/PED; close 1,8 s mãos/pata com água; 3,8 s montagem altera posição. | Validar procedimento e lado da lesão, manter uma ação por quadro. |
| 4.7 | P1/PED; 3,8 s curativo, 7,8 s balão com texto incompreensível; enquadramento muda. | Refazer instrução/legenda aprovada e posição de mãos; evitar demonstração ambígua. |
| 4.8 | P1; **duas Marias no mesmo quadro original**, persistem no vídeo (0–9,6 s); balão ~5,8 s ilegível. | Refazer a imagem primeiro com uma Maria ou divisões claras; depois animar. |
| 4.9 | P2; 7,8–9,6 s surgem ícones e fundo preto; desconexão com cartilha. | Encerrar com arte fixa, texto legível e resumo validado. |

### Capítulo 5 — João Engasgou! (9 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 5.1 | P3/P2; movimentos suaves, balões desaparecem após início. | Manter texto ou disponibilizar transcrição; conferir áudio. |
| 5.2 | P1; ~1,8 s balão novo com texto estranho; João corre com bolo, bola e cão mudam. | Não recriar corrida; usar quadro estável de advertência e voz correta. |
| 5.3 | P1/PED; 3,8 s corte para crianças, depois João na aflição; estado da expressão muda. | Sinal de engasgo constante, câmera fixa; não simular piora aleatória. |
| 5.4 | P0/PED; balões com sugestões de água/pular aparecem sem sinal claro de rejeição em todos os planos; crianças cercam João. | Revisão docente da arte e diálogo; marcar orientações inadequadas de maneira explícita. |
| 5.5 | P2/PED; padre e crianças alternam distância; João ajoelhado; cortes de 5,8 s. | Manter condição, enquadramento e sequência aprovados. |
| 5.6 | P0/PED; ~7,8–9,6 s Padre põe a mão no tórax de João e muda postura, embora roteiro fale sobre tossir. | Não inventar manobra; separar avaliação dos sinais e próxima ação. |
| 5.7 | P0; quadro composto com passos pequenos; vídeo perde subquadros, Maria e Padre fazem gestos imprecisos, João permanece com face roxa até ~9,6 s e outros aparentam comemorar. | Suspender aprovação. Refazer roteiro, imagem e clipe instruído por equipe da saúde, sem gerar manobra livremente; estado clínico coerente e adulto responsável. |
| 5.8 | P0/PED; 1,8–7,8 s há outra menina de tranças e roupa semelhante a Maria, Padre muda chapéu; aviso SAMU aparece com escrita alterada. | Revisar composição, mensagem de urgência (inclusive ordem e momento do acionamento) e recuperação com coordenação. |
| 5.9 | P2/PED; vestido de Maria muda, close de Caramelo, cartaz inferior some. | Preservar identidade e mensagem final; validar se a cena encerra sem minimizar gravidade. |

### Capítulo 6 — O Cachorro Bravo (9 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 6.1 | P2; cortes para Caramelo e cão desconhecido, várias posições. | Preservar distinção entre cães e distância. |
| 6.2 | P1; Caramelo se aproxima do cão desconhecido em 3,8–5,8 s, embora a fala alerte cautela. | Não aproximar animais, fixar distâncias; conservar reação. |
| 6.3 | P1; cão muda de deitado para em pé, João termina sorrindo perto do cão em 9,6 s. | Reação de alerta consistente, sem aproximação após rosnado. |
| 6.4 | P1/PED; mordida recomposta em 0–1,8 s; nuvens de poeira, cão desaparece, braço/lesão pouco evidente. | Mostrar pós-evento, não o ataque; ferimento discreto e posição consistente. |
| 6.5 | P0/PED; ~6,2–7,7 s Caramelo chega focinho a focinho do cão agressor; João e Maria continuam junto. | Manter todos afastados do agressor; roteiro e ação coerentes. |
| 6.6 | P1; ~7,8 s dois cães caramelos; posição das mãos/torneira varia e risos exagerados. | Regenerar com um Caramelo, lavagem aprovada, gestos pequenos e sem duplicidade. |
| 6.7 | P1/PED; ~7,8 s João surge segurando pote de café após advertência; possibilidade de ambiguidade. | Mostrar rejeição clara sem manipular substância; preservar texto. |
| 6.8 | P2; curativo e caminhada, balões desaparecem; 9,6 s volta dos personagens. | Corrigir continuidade, texto e localização. |
| 6.9 | P2/PED; cão agressor continua perto até 1,8 s, depois desaparece; título surge. | Distância segura, encerramento sem sugerir aproximação do agressor. |

### Capítulo 7 — A Nuvem de Abelhas (5 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 7.1 | P1; vestido muda amarelo → roxo, Padre perde chapéu, Caramelo some e reaparece; ~7,8 s surge mulher não prevista. | Regenerar com elenco fixo, roupa e objetos imutáveis. |
| 7.2 | P1; ~1,8 s dois Padres Cícero; ações mudam (graveto some/reaparece) e personagens se deslocam sem continuidade. | Prioridade de geração-piloto no Flow com cen_2.png e microgestos. |
| 7.3 | P2/PED; imagem bastante preservada porém gestos repetidos e personagem permanece próximo à árvore. | Rever distância do enxame e condição; manter texto, sem recriar ferroada. |
| 7.4 | P0/P1; imagem composta com subquadros; vídeo move/mescla divisórias, corta texto e modifica sequência (0–9,6 s). | Separar em quadros individuais ou manter página estática com divisórias fixas; validar o procedimento e a legibilidade. |
| 7.5 | P2; quatro subquadros permanecem identificáveis, texto muito pequeno e ações repetidas em paralelo. | Mostrar um subquadro por vez no mobile, sem misturar personagens e diálogos. |

### Capítulo 8 — O Marimbondo Caboclo (3 imagens e vídeos)

| Cena | Prioridade / evidência | Encaminhamento |
|---|---|---|
| 8.1 | P1; 1,8 s cenário muda, Padre desaparece; 3,8 s cão com orelha diferente; 7,8 s volta instantânea ao quadro. | Câmera fixa, composição e personagens preservados. |
| 8.2 | P3/P2; movimento muito sutil, mantém quadro, porém texto visual é denso. | Bom candidato de padrão visual, revisar voz, balões e segurança. |
| 8.3 | P0; arte mostra quatro etapas (ferroada, afastamento, ferrão, orientação), vídeo a partir de 0 s mostra apenas personagens conversando em outro local, sem quadro/ações previstas. | Refazer em subquadros separados; validar roteiro e procedimento e só depois animar. Expandir capítulo para 4–6 cenas conforme diretriz atual, se coordenação concordar. |

## 5. Ordenação de correções

**P0 — antes de qualquer apresentação a crianças:** 3.7, 4.2/4.6/4.7 (validar contexto animal), 5.4, 5.6, 5.7, 5.8, 6.5, 7.4, 8.3 e validação transversal de todos os conteúdos de saúde. Inclui também o acesso direto aos capítulos indisponíveis e os textos/clipes incompatíveis.  
**P1 — maior impacto visual:** 1.2–1.4, 1.6–1.7, 2.2, 2.4, 2.6, 2.8, 3.2, 3.4–3.6, 3.8, 4.2–4.4, 4.6–4.8, 5.2–5.3, 6.2–6.4, 6.6–6.7, 7.1–7.2, 8.1.  
**P2/P3:** conferir restantes, melhorar legibilidade/continuidade e aplicar padrão de encerramento.  
**Pendência prioritária:** reproduzir integralmente os 60 vídeos, escutar falas e conferir com os respectivos roteiros, além de validar cada procedimento de saúde. A triagem visual por amostras está concluída, mas ainda não é aceite audiovisual definitivo.

## 6. Processo para produzir substituições

1. Aprovar roteiro e conceito educativo com coordenação e docentes; registrar fonte da cartilha, revisão, locutor e texto exato.
2. Aprovar imagem de referência, conferir quantidade de personagens, identidade, anatomia, mãos, olhos, roupa e acessórios, cenário, direção de olhar, objeto de risco e posição da lesão. Cada quadrinho representa um único instante. Vários instantes requerem divisões visíveis. Balões apenas com a fala, sem nome do personagem.
3. Produzir animação com prompt independente (imagem → vídeo). Câmera fixa; movimentos sutis (olhos, respiração, rabo, expressão mínima), cenário fixo, sem reencenação do acidente, sem inventar texto, sem múltiplas figuras do mesmo personagem. Para subquadros, animar separadamente ou preservar a página como estática.
4. Direção de voz: João — voz infantil aguda, alegre, sotaque sertanejo natural; Maria — voz infantil clara, firme e cuidadosa, cadência estável; Padre — barítono idoso, sereno, paternal e pausado, sotaque nordestino; Caramelo não fala, só sons e expressão. Uma fala por locutor, sem confundir balões; silêncio/ambiência discreta, sem música desnecessária.
5. Revisar o início, meio e final e reproduzir integralmente; verificar áudio/visual juntos; conferir história → personagens → cenário → conceito educativo → balões → prompt de imagem → animação → direção de voz. Rejeitar quando houver um defeito crítico.
6. Salvar arte/arquivo novo em branch, vinculando nome, capítulo, cena, versão, prompt utilizado, referência, modelo (se identificável), data, duração, revisão técnica e responsável. Não sobrescrever versão de produção sem validação e preservar histórico Git.
7. Testar em mobile, tablet e desktop antes de abrir PR. Solicitar aprovação da coordenação para integração.

### 6.1 Geração piloto C7.2 (Google Flow)

Imagem original `static/cenas/capitulo_7/cen_2.png`. O serviço foi acessado com a conta Google conectada; a imagem foi carregada com autorização expressa para o envio e declaração de direitos. O usuário autorizou 24 créditos para **uma** geração, não geração irrestrita.

Prompt de animação submetido:

> Animate this exact 2D Brazilian Northeastern comic panel, using the uploaded image as the locked visual reference. Single continuous 8-second shot, fixed camera, no crops, no zoom or cuts. Exactly one João (straw hat, red plaid shirt, blue shorts), one Maria (yellow floral dress, braids), one Padre Cícero (elderly priest in black cassock and hat, white moustache, cane), one caramel dog, all remain in their exact positions and proportions. Preserve all original speech balloons and lettering without changing, adding, or animating text. Only subtle blinks, slight breathing, tiny hand gesture from Maria, gentle dog tail wagging, slight bee movement far from the children. João holds the twig still at a safe distance; do not show any contact, attack or sting. No cloning, morphing, new characters, new props, extra limbs, style shifts, face changes, or transitions. Audio: Maria alone says in Brazilian Portuguese, warmly but firmly, 'Nem pense nisso, João! Não mexa no ninho das abelhas com esse graveto!' Young natural clear voice, gentle rural Northeastern accent, steady cadence. Natural quiet ambience, no music. Keep the last frame consistent with the first.

**Status:** Google Flow gerou vídeo de 8,04 s (1280×720, 24 fps, faixa de áudio presente), baixado e inspecionado a 1 fps de 0 a 7 s. Visualmente melhora substancialmente a identidade e continuidade: um único Padre, Maria com gesto pequeno, João e Caramelo estáveis, nenhum corte de câmera ou duplicação nas oito amostras. Porém há corte do topo e rodapé: o balão superior esquerdo perde o começo e o inferior fica junto à borda; a referência 3:2 foi recortada para 16:9. O áudio não pôde ser escutado pelo modelo. Assim, **piloto não aprovado para substituição definitiva**. Próxima geração: preparar referência em tela 16:9 com margens neutras sem cortar (letterbox/pillarbox), validar áudio e texto. A versão de revisão, recomprimida a 720p, fica em `docs/auditoria/pilotos/c7-cena2-piloto-revisao.mp4`, fora de static, sem trocar o vídeo atual. [Projeto no Flow](https://flow.google.com/project/6851cb2b-2189-44c2-a4d5-38e8327e230a/edit/6d21cbcd-404b-40c2-aaa6-4b777b352b34). Não foi autorizada outra geração.

## 7. Correções técnicas nesta branch

- Alteração no template do capítulo: vídeo respeita a proporção original e fica contido no quadro. Imagem e vídeo em um contêiner próprio; controles ficam fora do quadro. Play/Parar explícito, teclado, sem loop, fim da cena retorna ao quadro, uma reprodução ativa por vez; erro mantém imagem. Interrupção quando sai da área observável ou aba fica oculta. Redução de animações quando preferência do dispositivo é movimento reduzido.
- Botão de mapa fora da imagem; remoção de caixa didática vazia ou Lottie com arquivo inexistente, condicional no router. Mantidos os textos e procedimentos originais (não certificados pela auditoria).
- Testes: renderização Jinja dos 8 capítulos disponíveis com 60 vídeos e 60 controles; verificação de ausência de loop dos MP4, preload none e ausência de Lottie inexistente; sintaxe do JavaScript conferida em Node.js. Ainda **não** houve teste end-to-end do navegador, Render, aparelho real, ou execução integral da suíte do projeto.

## 8. Checklist formal para aprovação da coordenação

- [ ] Cada capítulo tem storyboard aprovado com roteiro, falas, personagem e fonte de saúde.
- [ ] Todos os 60 vídeos vistos integralmente, com escuta e reprodução contínua; registro de áudio e imagem; todas as mídias novas avaliadas.
- [ ] Zero duplicações, mudança espontânea de figurino, morph ou deformação anatômica, troca de ferimento e texto ilegível/errado.
- [ ] Ações de risco e procedimentos têm revisão técnico-pedagógica, incluindo cenário pós-acidente e chamada de adulto/serviço competente.
- [ ] Testes com leitor de tela, teclado, toque, pausar/prosseguir, contraste, ampliação de texto, celular/tablet/desktop, navegador Safari/Chrome.
- [ ] Revisar quiz, feedback e conquistas em relação ao conteúdo aprovado; mapa e contatos atualizados.
- [ ] Teste real com participantes e responsáveis conforme autorização institucional, documentar feedback sem expor dados pessoais de menores.
- [ ] Registro de versão e confirmação do Render. Coordenação aprova o lote; Cleilton aprova integração. Próximos capítulos somente depois de aprovado o padrão.
- [ ] Em fase posterior: CDN/object storage, cache, compressão, banco de metadados e mensuração de performance.

**Conclusão:** o projeto tem base promissora e oito capítulos implementados, mas a inconsistência dos vídeos de IA é real e em alguns casos compromete a mensagem de saúde. A estratégia correta é corrigir o padrão e o conteúdo antes de ampliar a quantidade de capítulos. Aumentar a qualidade e previsibilidade é mais importante que gerar novos vídeos indiscriminadamente.
