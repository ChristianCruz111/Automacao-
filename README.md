# Um robô que enxerga a tela

Aula prática de **Automação de Desktop com Python, VS Code e OpenCV** — IFAL Maceió (Prof. Augusto César).

O robô **acha** o editor de texto na tela, **clica** nele, **escreve** um relatório e **fotografa** a tela, com planos B em cadeia e a tecla **Esc** como botão de emergência.

## Como rodar

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
python teste.py
```

> Use `opencv-python` (não a versão `headless`), escala de tela em 100% e, se possível, um único monitor.
> No macOS, libere **Acessibilidade** e **Gravação de Tela**. No Linux, use uma sessão **X11**.

## Arquivos

| Arquivo | Cenário | Técnica |
|---|---|---|
| `visao.py` | — | Funções de captura e localização (uma por limitação) |
| `teste.py` | Passo 0 | Confere a instalação e o fator de escala |
| `01_posicao_fixa.py` | 1 · A posição fixa quebra | Mostra a falha da coordenada fixa |
| `02_indicacao.py` | 1 | Posição por indicação (F8) |
| `03_teclado.py` | 2 · O texto vai para a janela errada | Clicar no alvo antes de digitar |
| `04_referencia.py` | 3 · Ninguém por perto | Recorta a imagem de referência |
| `05_localizar.py` | 3 | Template matching e limiar |
| `06_esperar.py` | 4 · O alvo ainda não apareceu | Espera com limite de tempo |
| `07_multiescala.py` | 5 · O alvo mudou de tamanho | Template matching multiescala |
| `08_alvo_verde.py` | 6 · A aparência muda, a cor não | Botão verde de teste |
| `09_localizar_cor.py` | 6 | Detecção por cor em HSV |
| `10_projeto.py` | Projeto final | Plano B em cadeia + Esc |
| `11_desafios.py` | Desafios extras | 3 repetições, marcação no `resultado.png`, várias ocorrências |

Os arquivos `referencia.png`, `referencia_antiga.png`, `achado.png`, `visto_HHMMSS.png` e `resultado.png` são gerados ao rodar os scripts.

## Método: problema → limitação → outra técnica

| # | Problema | Limitação | Técnica que resolve | Limitação da nova técnica |
|---|---|---|---|---|
| 1 | Clicar com coordenada fixa | Quebra se a janela mudar de lugar | Posição por indicação (F8) | Precisa de uma pessoa a cada execução |
| 2 | O texto cai na janela errada | O teclado escreve na janela em foco | Clicar no alvo antes de digitar | Ainda é preciso saber onde clicar |
| 3 | Rodar sem ninguém por perto | A indicação exige um humano | OpenCV com imagem de referência | Só acha se o alvo estiver visível e parecido |
| 4 | O alvo ainda não apareceu | Uma busca só olha um instante | Espera com limite de tempo | Perde-se o timeout se o alvo nunca vier |
| 5 | O alvo mudou de tamanho | O template compara pixel a pixel | Template matching multiescala | Mais lento; mais risco de falso positivo |
| 6 | A aparência muda, a cor não | Nenhum recorte serve de referência | Detecção por cor (HSV) | Outra área grande da mesma cor confunde |
| 7 | Nenhuma técnica é perfeita | Falhas imprevistas | Plano B em cadeia + Esc | Mais código e mais testes |

## Respostas da atividade

**Cenário 1 — o que o robô viu na segunda vez?**
Depois de mover ou redimensionar a janela, o recorte `visto_HHMMSS.png` mostra outra coisa (a área de trabalho, outra janela ou outra parte do editor). A coordenada é da tela, não do alvo.

**Cenário 3 — similaridade com o alvo visível e coberto**
Com o alvo visível, a similaridade fica alta (acima de 0,90). Com o alvo coberto por outra janela, cai bastante (em geral abaixo de 0,50) e nenhum limiar razoável aceita o achado. *(Os valores exatos dependem da tela de cada máquina.)*

### Teste de robustez (`10_projeto.py`) — marque depois de rodar

- [ ] **Editor no mesmo lugar:** o passo 1 (escala única) achou o alvo.
- [ ] **Editor fechado:** abri o editor durante a espera e o robô o encontrou.
- [ ] **Editor coberto:** o OpenCV não achou, e usei o F8 (plano B).
- [ ] **Esc no meio da execução:** o robô parou na hora.

## Perguntas de verificação

1. **Por que uma coordenada fixa falha em outro computador?**
   Porque a coordenada é da tela, não do alvo: ela muda com a posição da janela, a resolução, a escala e o computador.

2. **Qual limitação da indicação o OpenCV resolve, e qual limitação ele traz?**
   Resolve a dependência de uma pessoa a cada execução. Traz a limitação de só achar o alvo se ele estiver visível e parecido com a referência.

3. **O que significa uma similaridade de 0,95? E de 0,40?**
   0,95: muito parecido, quase certamente é o alvo. 0,40: pouco parecido, provavelmente é outra coisa.

4. **Por que clicamos no centro do alvo e não no canto?**
   O OpenCV devolve o canto superior esquerdo. O centro cai dentro do alvo; um clique no canto pode acertar a borda ou errar.

5. **O texto do robô apareceu dentro do editor de código. O que aconteceu e como evitar?**
   O teclado escreve na janela em foco, e o foco estava no editor de código. Evita-se clicando no alvo (e fazendo uma pausa curta) antes de digitar.

## O que ainda falha — próximos passos

| Ainda falha | Próxima porta |
|---|---|
| Alvo coberto por outra janela | Seletores de acessibilidade (ex.: `pywinauto` no Windows) |
| Mudou o tema (claro, escuro, cores) | OCR: ler o texto da tela |
| Falso positivo | ORB e SIFT no OpenCV |
| Quero uma API mais simples | Bibliotecas com API parecida com a do PyAutoGUI |
