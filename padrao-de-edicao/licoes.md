# Lições aprendidas (críticas e elogios do dono)

Cada lição é uma regra verificável. Ler antes de cada trabalho e conferir no portão final.

| # | Data | O que ele disse | Regra |
|---|---|---|---|
| 1 | 28/11/2026 | "Quando começa é estranho" (cortes do Gabriel Breier) | Quadro 0 sem preto, sem olho fechado e sem palavra pela metade; áudio entra 2 a 3 quadros antes da primeira sílaba com fade-in de 15 a 30 ms; impacto no quadro 0 (som + punch-in ou texto-gancho) |
| 2 | 28/11/2026 | "Quando termina também, não tem fade out pra sair bonito" | Terminar em frase completa; 0,5 a 0,8 s de respiro com push-in lento; música resolve; fade de vídeo de 0,3 a 0,5 s e de áudio de 0,8 s; entregar também a versão `_loop` |
| 3 | 28/11/2026 | "Música de fundo" | Trilha em todo corte, no clima dark (ver §7 do manual: −20 a −26 dB abaixo da voz, com ducking) |
| 4 | 28/11/2026 | "A edição tá boa, mas dá pra melhorar; tem que prender porque o vídeo é curto" | Algo muda a cada 2 a 4 s; cada frase forte vira uma imagem própria; meta de cada quesito ≥ melhor referência |
| 5 | 28/11/2026 | "A capa é ruim" | Seguir a §11 do manual: quadro real expressivo, texto curto enorme, teste de miniatura em 160 px, 3 variações |
| 6 | 28/11/2026 | "Algumas legendas das referências não são tão bonitas; capte o que tem de bom e faça melhor" | Nunca copiar referência: separar excelente / fraco / como fazemos melhor; legenda testada em 3 estilos antes de fixar |
| 7 | 28/11/2026 | "Reduza a quantidade de vezes que vou ter que pedir" | Seguir este manual sem pedir aprovação entre etapas; registrar toda crítica como lição; nunca repetir erro já registrado |
| 8 | 28/11/2026 | "Vamos fazer edições dark, rico, escuro, sem coisas claras" | Identidade DARK RICO da §5A do manual: preto/carvão + branco quente + um acento dourado. Nada de palco claro |
| 9 | 28/11/2026 | "Cores nas palavras que não têm nada a ver, tipo um 'não' ficar verde" | Cor só com significado: no máximo 1 palavra dourada por frase, e só se carregar a ideia; vermelho só para perda/risco real; na dúvida, branco |
| 10 | 28/11/2026 | "Sem falar no começo do vídeo (breier · corte)" | Nenhum crédito ou selo na abertura. Crédito no .txt do post e discreto no respiro final |
| 11 | 28/11/2026 | Quer músicas "slowed & reverb" baixinhas para não levar direitos autorais | Volume baixo não evita direitos: entregar `_sem-musica` (música entra pelo app) e `_com-musica` (prévia), e avisar no relatório |
| 12 | 28/11/2026 | "Quero que faça apenas um vídeo, a melhor parte que cativa, e para economizar tokens" | 1 corte por vídeo (o melhor gancho). Escolha pela transcrição; quadros detalhados só do trecho escolhido; prévias em baixa antes do render final; no máximo 3 rodadas de correção; 2 variações de capa |
| 13 | 28/11/2026 | (achado na revisão v3, não foi crítica dele) Legendas do v2 com 16–20% das palavras fora de sincronia | Antes de editar, conferir que ≥ 95% das palavras da transcrição caem sobre voz; se não, retranscrever o trecho com whisper `-nfa -dtw large.v3.turbo` e alinhar pela energia (`_ferramentas\scriptslinhar_dtw.py`) |
| 14 | 28/11/2026 | "Coloque em pastas separadas para eu não me confundir"; exports da v1 tinham sumido | Cada versão nova vai para a próxima pasta numerada em `exportados\<criador>_<video>\` (ex.: `4-v3`). Nunca soltar arquivos na raiz de `exportados` e **nunca apagar exports** de versões anteriores (o que não for entregue vai para `projetos\...\<nome>_nao_entregues`) |
| 15 | 28/11/2026 | "Sempre que fazer os vídeos, após terminar, abra sozinho" | Último passo de toda entrega: abrir a pasta da versão no Explorer com o vídeo recomendado selecionado (`explorer /select,"<mp4>"`), sem perguntar |
| 16 | 29/11/2026 | Quer, no fim de todo vídeo, ~6 s de vinheta dark da marca ("Experience"), com a música continuando e abaixando devagar | Usar a vinheta fixa de `marca\outro\` em todo corte (§5B do manual); música baixando até o silêncio no fim dela |
| 17 | 29/11/2026 | Está montando a música no CapCut | Quando ele monta no CapCut: entregar o corte sem música e sem vinheta, e informar onde encaixar cada coisa |
