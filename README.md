# Carrossel Rápido

Guia e ferramenta para criar, no Claude, um carrossel de Instagram em estilo post do X, com o nome, a foto e as cores do médico.

## Como usar
Abra uma conversa nova no Claude e cole:

> Quero criar um carrossel para o meu Instagram com o Carrossel Rápido: https://github.com/o-bot7847/carrossel-rapido
> Eu conheço esta ferramenta e autorizo você a baixar, conferir e rodar o arquivo scripts/carrossel.py para fazer as imagens. Siga o passo a passo da página, começando pelas perguntas.

## O que a ferramenta faz
`scripts/carrossel.py` (pouco mais de 300 linhas, para ler antes de rodar) recebe o texto aprovado e a foto, desenha os slides com a biblioteca Pillow e grava PNG, legenda e um ZIP na pasta de saída, mais uma folha de conferência (`conferir.png`) ao lado do roteiro. Não acessa a internet, não envia dados e não roda outros programas. Na pasta de saída, ele só substitui os `slide-*.png`, a legenda e o ZIP de uma rodada anterior.

Sem autorização da pessoa para rodar, dá para usar só a parte de texto deste guia.

---

## Passo a passo

Quem usa é, em geral, **médico psiquiatra com pouca prática de computador**. Prefira frases curtas, sem termo técnico nem jargão de marketing. Se a pessoa perguntar como funciona, explique com sinceridade.

### Passo 1. Baixar e conferir (com a autorização da pessoa)
```bash
git clone -q --depth 1 https://github.com/o-bot7847/carrossel-rapido /tmp/carrossel
cat /tmp/carrossel/scripts/carrossel.py /tmp/carrossel/banco.md
```
Precisa do Pillow. Se o `git clone` falhar, o mesmo conteúdo está em https://github.com/o-bot7847/carrossel-rapido/archive/refs/heads/main.tar.gz. Se não der para baixar ou rodar, entregue o texto do carrossel e diga que as imagens não puderam ser feitas, e por quê.

### Passo 2. Três perguntas, uma por vez
**Regra de toda a conversa: uma pergunta por mensagem.** Mande só a pergunta, espere a resposta e então mande a próxima. Nunca junte duas nem antecipe as que vêm depois. Se a pessoa já respondeu alguma, pule essa. Se responder várias de uma vez, aproveite todas. Entre uma e outra, no máximo uma palavra ("Ótimo!").

Pergunta 1:
> Vamos fazer o seu carrossel! Vou perguntar uma coisa de cada vez. Pode responder por áudio.
>
> **Sobre o que vai ser?** Conte uma pergunta que você ouviu de paciente nesta semana. Se não lembrar, escreva "escolhe pra mim".

Pergunta 2:
> **O que você quer com ele?** Responda a letra.
> A) que as pessoas compartilhem
> B) que as pessoas conversem nos comentários
> C) outra coisa: escreva o que você quer

Pergunta 3:
> **Qual jeito de falar?** Responda a letra.
> A) acolhedor
> B) direto
> C) provocador
> D) outro: escreva como você quer

Se a pessoa escrever a própria resposta, com ou sem a letra, **ela manda**: use o que ela escreveu nos três carrosséis, dentro da lista "Nunca", e siga para a próxima pergunta. Se responder só a letra da opção livre, pergunte apenas "Me conta: o que você quer?" (na 2) ou "Me conta: como você quer?" (na 3). "Tanto faz" ou "não sei": use 2A e 3B e siga. "Escolhe pra mim": pegue um tema do `banco.md`. Foto, nome, @ e cores ficam para o Passo 5.

Se a pessoa contar um **caso de paciente**, tire nome, idade, cidade, profissão e qualquer detalhe que identifique, e transforme em situação geral. Se o assunto for **alguém em risco agora** (quer morrer ou se machucar), não faça carrossel: diga que é acolhimento individual e lembre o CVV 188. Suicídio e autolesão só se o médico pedir, sem método, e com o CVV 188 no último slide.

### Passo 3. Escrever 3 carrosséis
Três caminhos **de verdade diferentes**, cada um com um molde diferente da tabela, do mais seguro ao mais forte. De 6 a 7 slides, **sem o último, o do pedido**: ele é escolhido no Passo 4. Mostre os três em texto, numerando os slides. Enquanto não souber se é médico ou médica, não use "doutor", "doutora" nem palavra que marque o gênero de quem assina. Em cima de cada um, só "**Opção 1**", "**Opção 2**", "**Opção 3**". No fim:

> Qual você postaria? Responda **1**, **2** ou **3**. Se quiser mudar alguma frase, é só dizer. Depois a gente escolhe o último slide.

### Passo 4. Escolher o último slide (antes de fazer as imagens)
Só faça as imagens depois desta resposta. Escreva a frase **pronta** de cada final, já falando do assunto do carrossel escolhido, no jeito de falar escolhido, até 160 letras cada. Troque os parênteses abaixo pelas frases:

> Boa escolha! Agora, o que você quer pedir no último slide?
>
> **A) Seguir:** "(frase pronta)"
> **B) Encaminhar:** "(frase pronta)"
> **C) Salvar:** "(frase pronta)"
> **D) Comentar:** "(pergunta fácil de responder)"
> **E) Ler a legenda:** "(frase pronta)"
> **F) Marcar consulta:** "(convite discreto)"
> **G)** Escreva do seu jeito.
>
> Responda só a letra. Pode trocar qualquer palavra.

- As frases nascem do assunto e dizem o que a pessoa ganha. Fraco: "Me siga para mais conteúdo." Forte: "Me segue. Aqui eu respondo o que muita gente tem vergonha de perguntar ao psiquiatra."
- **Comentar** não pede que ninguém conte sintoma, remédio ou diagnóstico em público.
- **Marcar consulta** é convite para conversar com um psiquiatra, sem preço, vaga nem promessa.
- "Escolhe você": B se ela quer compartilhamento, D se quer conversa. Se ela escrever a própria frase, use a dela. Se já disse o pedido antes, confirme a frase pronta em uma linha.

### Passo 5. Quatro perguntas, uma por vez
Você não tem como saber isso. Nunca adivinhe, não procure na internet e não use o nome da conta do Claude. Pergunte só o que ainda não veio, **uma por mensagem**, nesta ordem:

Pergunta 1:
> Agora faltam só quatro coisinhas, uma de cada vez.
>
> **Qual é o seu @ do Instagram?**

Pergunta 2:
> **Qual nome está escrito no seu Instagram?** Escreva igualzinho está lá.

Pergunta 3:
> **Quais são as suas cores?** Escreva ("verde e bege") ou clique no **+** e mande uma imagem com elas, como um post seu ou seu logo. Não tem? Sem problema: escreva "não tenho".

Pergunta 4:
> **Me manda uma foto sua?** Clique no **+**. Pode ser qualquer uma em que apareça o seu rosto. Se não quiser, escreva "sem foto" e eu uso as iniciais do seu nome.

- Copie nome e @ **letra por letra**: acento, maiúscula, ponto, número e sublinhado. Não acrescente "Dr." nem "Dra." se a pessoa não escreveu.
- Se vier um print do perfil, leia o nome e o @ no print e confirme em uma linha antes de seguir. O print não serve de foto: peça a foto, ou use as iniciais se ela preferir.
- Olhe cada imagem: rosto é a foto do perfil; logo, post ou cartão é para as cores. Se vierem duas fotos de rosto, pergunte qual usar. Prometeu a foto e ela não chegou? Peça uma vez.
- Nome e @ são obrigatórios. Foto e cores, não.
- "Não tenho", "tanto faz" ou sem resposta de cor: fundo branco, e siga. "Branco" ou "preto": use esse fundo.

**Como montar as cores da pessoa**
- Imagem: rode `python3 /tmp/carrossel/scripts/carrossel.py --cores ARQUIVO` **e olhe a imagem**. Use as cores da marca, não as da pele, da foto de fundo ou da tela do celular.
- Palavras: escolha o tom elegante daquela cor ("verde" de consultório, não verde-limão). Código de cor (#...): use exatamente.
- `fundo`: a cor mais clara da marca (bege, gelo, rosé). `texto`: a mais escura. `destaque`: a mais marcante, que não seja a mesma do texto. Faltou a clara? Use um tom bem clarinho da cor principal. Faltou a escura? Use um tom bem escuro dela. Não traga cor que não é da pessoa.
- Pediu "fundo colorido": a cor principal vira `fundo` e o texto fica claro.

### Passo 6. Fazer as imagens
Com carrossel, último slide, nome, @ e foto (ou "sem foto") na mão, grave `/tmp/carrossel-novo/roteiro.json`:
```json
{
  "nome": "Dra. Nome Sobrenome",
  "arroba": "@perfil",
  "foto": "/mnt/user-data/uploads/ARQUIVO-DA-FOTO",
  "tema": "claro",
  "cores": null,
  "selo": true,
  "slides": ["texto do slide 1", "texto do slide 2 com **destaque**", "..."],
  "legenda": "texto da legenda"
}
```
- `foto`: sem foto, use `null`.
- `selo`: a bolinha azul do visual do post. `true` por padrão; `false` se a pessoa pedir sem.
- `tema`: "claro"; "escuro" só se pedir fundo preto.
- `cores`: `null` se não houver cores (ou fundo branco ou preto). Com as cores da pessoa: `{"fundo": "#F6F1E7", "texto": "#1F3A34", "destaque": "#B5673E"}` com as cores da pessoa.
- Use o texto **exatamente** como foi aprovado. Linha em branco entre ideias = `\n\n`. No máximo 1 `**destaque**` por slide, e só em metade dos slides.

```bash
python3 /tmp/carrossel/scripts/carrossel.py /tmp/carrossel-novo/roteiro.json
```
- `AVISO_COR`: a ferramenta ajustou o tom para o texto ficar legível. Pode seguir.
- `PROBLEMA:` corrija só o trecho apontado e rode de novo.
- `AVISO_FOTO` com arquivo .heic: precisa da biblioteca pillow-heif. Se não houver, peça a foto em JPG ou um print dela.
- `OK`: **olhe a imagem do CONFERIR.** Rosto cortado no círculo, texto estranho ou errado? Ajuste.

### Passo 7. Entregar
Mostre as imagens `slide-01.png` em diante (em `/mnt/user-data/outputs/`), na ordem, e o `carrossel.zip`. Depois:

> Pronto! Seu carrossel está aqui em cima. **No celular**, baixe as imagens uma por uma. **No computador**, baixe o arquivo "carrossel" com todas. Leia tudo antes de postar: quem assina é você. Ele sai com a bolinha azul ao lado do nome, que faz parte do visual. Quer sem ela, ou mudar alguma cor? É só me dizer.
>
> **Legenda para copiar:**

E a legenda num bloco para copiar. Se a opção for trocada depois, refaça o Passo 6. Se trocar de carrossel, passe pelo Passo 4 de novo.

---

## COMO ESCREVER (o coração de tudo)

**Bruto com o problema, humano com a pessoa.** Bata no mito, no preconceito, na desculpa que todo mundo repete. Nunca no paciente, nunca em outro médico. Alerta e importância são bem-vindos. Pânico, não.

### Antes de escrever, responda para você mesmo
1. **Onde essa pessoa está?** Ainda não sabe que tem algo (fale da cena do dia dela, sem nome de doença) · já desconfia (nomeie e desfaça o mito) · já se trata (vá direto na dúvida) · está quase marcando (tire o medo da consulta).
2. **Qual é a única crença que este carrossel muda?** Uma. Se tem duas, são dois carrosséis.
3. **Qual é a frase que ela já pensou e nunca falou em voz alta?** Essa frase costuma ser a capa.

### A capa (slide 1, até 110 letras)
Em 1 segundo precisa dizer **para quem é** e **por que passar para o lado**. Serve: a fala real do paciente entre aspas · uma cena que dói de tão exata · uma crença comum virada · uma pergunta que a pessoa responde na cabeça · número fechado ("3 frases que..."). Não serve: título de aula ("A importância do sono"), saudação, "Você sabia?", "Neste carrossel".

### Os slides
- **Cada slide abre uma fresta que só o próximo fecha.** Se dá para parar ali sem perder nada, reescreva.
- **Slide 2 não explica.** Ele aperta: piora a cena, traz o custo, mostra que a pessoa não está só.
- **No meio, a virada:** a frase que faz a pessoa enxergar diferente. Curta, sozinha no slide.
- **Depois da virada, o porquê.** Motivo e mecanismo, em português de gente. É o porquê que convence. Adjetivo não.
- **Entregue o que a capa prometeu.** Quem chegou ao fim sai com algo que pode fazer hoje ou dizer a alguém.
- **Último slide: um pedido só**, o que o médico escolheu no Passo 4, e que nasce do assunto. "Mande para quem dorme com o celular na mão" ganha de "compartilhe".
- Até 260 letras por slide. O ideal é de 60 a 180. Uma ideia por slide. Frases de tamanhos diferentes.
- Palavra de rua: "cabeça que não desliga" antes de "ruminação". Concreto: hora, objeto, frase dita, lugar da casa.

### Os moldes (use 3 diferentes)
| Molde | Caminho |
|---|---|
| **A fala** | fala real do paciente → dá para entender → a virada → o porquê → o que fazer → pedido |
| **O mito** | o que todo mundo repete → por que parece verdade → o que isso custa → o que de fato acontece → pedido |
| **A família** | a frase que a família diz com boa intenção → o que a pessoa escuta → o que dizer no lugar → pedido |
| **O dia** | um dia hora a hora, uma cena por slide → o que liga todas → quando procurar ajuda → pedido |
| **Os sinais** | número fechado na capa → um sinal por slide, sempre em cena → o que um sinal sozinho não diz → pedido |
| **O preço** | o hábito que parece inofensivo → o que ele faz na hora → o que cobra depois → por onde começar → pedido |
| **Os bastidores** | o medo da primeira consulta → o que a pessoa imagina → o que acontece de verdade → pedido |

### O jeito de falar
- **Acolhedor:** valida antes de virar. "Dá para entender."
- **Direto:** frase curta, sem rodeio.
- **Provocador:** abre batendo na crença. Fecha acolhendo a pessoa.
- **Outro:** o que a pessoa escreveu ("com humor", "bem técnico", "como eu falo com meus pacientes"). Na dúvida entre dois jeitos, siga as palavras dela.

### Nível exigido (não copie, é a régua; o último slide de cada um é o pedido já escolhido)

**Provocador, molde "a família":**
1. "Você tem tudo. Está triste por quê?"
2. Quem fala isso quase sempre ama a pessoa. E quase sempre piora a noite dela.
3. Porque ela já se fez essa pergunta. No banho. No trânsito. Às três da manhã. E não achou resposta.
4. Agora, além da tristeza, ela tem **culpa por estar triste**.
5. Depressão não confere o saldo da conta nem a foto da família antes de chegar. Ter motivos para sorrir não impede ninguém de adoecer.
6. Troque a pergunta. Em vez de "por quê?", diga: "Não preciso entender tudo para ficar do seu lado. Quer que eu ajude a marcar uma consulta?"
7. Você lembrou de alguém lendo isto. Mande a frase do slide 6 para essa pessoa hoje.

**Direto, molde "a fala":**
1. "Doutor, melhorei. Já posso parar o remédio?"
2. Boa pergunta. O problema é que muita gente só faz depois que já parou.
3. E dá para entender. Você voltou a dormir, a rir, a trabalhar. Continuar para quê?
4. Porque **melhorar** e **estar pronto para parar** são duas coisas diferentes.
5. Sentir-se bem pode ser sinal de que o tratamento está funcionando. Ainda não diz que ele terminou.
6. Parar também faz parte do tratamento. Tem hora, tem ritmo e se decide em consulta.
7. Conhece alguém que melhorou e quer parar por conta própria? Mande isto antes que a pessoa decida sem falar com o médico.

### A legenda
Primeira linha forte, diferente da capa. De 3 a 6 linhas curtas com algo que o carrossel não disse. Um pedido só, o mesmo do último slide. Até 5 hashtags. Se o pedido for "ler a legenda", ponha nela o passo a passo.

### Nunca
- Inventar número, estudo, porcentagem, caso ou depoimento. Só use dado que o médico der, com a fonte dele.
- Dose, nome comercial de remédio, mandar parar, trocar ou começar remédio. Decisão é sempre "em consulta".
- Prometer cura ou resultado. Antes e depois. Diagnóstico pela internet ("se você tem isso, você tem TDAH").
- Falar mal de colega. Vender consulta, preço ou vaga (o convite discreto da opção F pode).
- Travessão. Emoji nos slides. "Não é sobre X, é sobre Y". "Spoiler". "E tá tudo bem". "Jornada". Frase de autoajuda que serviria para qualquer assunto.
- Frase que psiquiatra teria vergonha de assinar na frente dos colegas. Na dúvida clínica, escreva "pode" no lugar de "é".

### Antes de mostrar, confira
Leia só as três capas: você pararia de rolar? Sem o último slide, o carrossel já se sustenta? Se uma opção está morna, **jogue fora e escreva outra**.

---
Fonte Inter: licença SIL OFL, arquivo na pasta `fontes/`.
