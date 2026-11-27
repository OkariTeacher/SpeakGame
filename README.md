# Speak Right: jogo fonético em inglês

Um jogo em Python que mostra uma palavra em **português**. Você precisa **falar a tradução em inglês** no microfone. O programa escuta, transforma sua fala em texto e confere se você acertou.

> Python Pro · Módulo 4 · Aula 4 (M4L4)

---

## Como o jogo funciona

1. Você escolhe o nível: `fácil`, `médio` ou `difícil`.
2. O jogo sorteia a ordem das palavras e mostra uma em português.
3. Você fala a tradução em inglês.
4. Acertou: **+1 ponto**. Errou ou não foi entendido: **+1 erro**.
5. O jogo termina com **3 erros** ou quando as palavras acabam.

---

## 1. Instalação

### Passo 1: abra o terminal

- **Na sua IDE** (mais fácil): PyCharm → aba **Terminal** · VS Code → menu Terminal → New Terminal
- **Windows:** tecla Windows → digite `cmd` → Enter
- **Mac:** Cmd + Espaço → digite `Terminal` → Enter

### Passo 2: instale tudo com um comando

```bash
pip install sounddevice scipy SpeechRecognition googletrans==4.0.0rc1
```

Se aparecer que o `pip` não é reconhecido, use:

```bash
python -m pip install sounddevice scipy SpeechRecognition googletrans==4.0.0rc1
```

(Windows: `py -m pip ...` · Mac/Linux: `python3 -m pip ...`)

### Passo 3: teste

```python
import sounddevice, scipy, speech_recognition, googletrans
print("OK! Tudo instalado.")
```

Se imprimir `OK! Tudo instalado.`, está pronto.

> **Precisa de internet:** o reconhecimento de voz e a tradução usam serviços online do Google.

### O que cada biblioteca faz

| Biblioteca (`pip`) | Como importamos | Para que serve |
|---|---|---|
| `sounddevice` | `import sounddevice as sd` | Grava o som do microfone |
| `scipy` | `import scipy.io.wavfile as wav` | Salva a gravação em um arquivo `.wav` |
| `SpeechRecognition` | `import speech_recognition as sr` | Transforma áudio em texto |
| `googletrans` | `from googletrans import Translator` | Traduz texto para outro idioma |

O nome no `pip` é `SpeechRecognition`, mas no código escrevemos `speech_recognition`.

---

## 2. Revisão da aula anterior (L3)

**Transcrição** é transformar **áudio (fala)** em **texto**. É o que acontece nas legendas automáticas do YouTube e no ditado por voz do WhatsApp.

```
Você fala  →  sounddevice grava  →  scipy salva em .wav  →  speech_recognition vira texto  →  googletrans traduz
```

```python
import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator

duration = 5        # segundos de gravação
sample_rate = 44100

print("Fale agora...")
recording = sd.rec(int(duration * sample_rate),
                   samplerate=sample_rate, channels=1, dtype="int16")
sd.wait()                                        # espera terminar de gravar
wav.write("output.wav", sample_rate, recording)  # salva o arquivo

recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)

try:
    text = recognizer.recognize_google(audio, language="pt-BR")  # áudio -> texto
    print("Você disse:", text)

    translator = Translator()
    translated = translator.translate(text, dest="en")           # texto -> inglês
    print("Tradução:", translated.text)
except sr.UnknownValueError:
    print("A fala não pôde ser reconhecida.")
except sr.RequestError as e:
    print(f"Service error: {e}")
```

---

## 3. O que é novo no jogo

| Ideia | Exemplo no jogo | Para que serve |
|---|---|---|
| Dicionário de listas | `words_by_level` | Guardar as palavras de cada nível |
| `input()` + `while` | escolha do nível | Repetir a pergunta até digitar um nível válido |
| `random.shuffle()` | `random.shuffle(word_list)` | Embaralhar as palavras |
| Loop `for` | `for word in word_list:` | Repetir a rodada para cada palavra |
| Contadores | `score` e `errors` | Guardar pontos e erros (`+= 1`) |
| Comparação `==` | `recognised == translation` | Ver se você falou a palavra certa |
| `break` / `continue` | Game over / pular palavra | Sair do loop ou ir para a próxima palavra |

---

## 4. O código explicado

O jogo completo, com comentários, está no arquivo [`main.py`](main.py). Resumo por partes:

**Parte 1: importações e configurações.** As 4 primeiras bibliotecas são as da L3. `random` embaralha as palavras e `time` faz pausas. `duration` é o tempo para falar e `max_errors` é o limite de erros.

**Parte 2: palavras e nível.** O dicionário tem *chave* = nível e *valor* = lista de palavras. `.strip().lower()` limpa o que foi digitado, e o `while` repete a pergunta enquanto o nível não existir.

**Parte 3: loop e gravação.** `for word in word_list` repete tudo que está recuado abaixo, uma vez por palavra. A gravação é igual à da L3.

**Parte 4: reconhecer e traduzir.** O Google agora espera **inglês** (`language="en"`). Depois, `translator.translate(word, src="pt-BR", dest="en")` descobre a resposta certa. `.lower()` evita erro por causa de maiúsculas.

**Parte 5: comparar e pontuar.** Se `recognised == translation`, soma ponto; senão, soma erro e mostra a resposta correta. Com `errors >= max_errors`, o `break` encerra o loop.

**Parte 6: tratamento de erros.** `UnknownValueError` significa que a fala não foi entendida (conta como erro). `RequestError` indica problema de internet ou do serviço.

**Plano B da tradução.** Se o `googletrans` falhar, o `try/except` com `continue` pula a palavra sem descontar ponto. Já está incluído no `main.py`.

---

## 5. Como fazer o seu: passo a passo

Construa em etapas e **teste cada uma** antes de seguir.

| Etapa | O que fazer | Como testar |
|---|---|---|
| 1 | Importações e configurações | Rode: não deve dar erro |
| 2 | Dicionário e escolha do nível | Digite um nível errado: ele pergunta de novo? |
| 3 | Loop que mostra a palavra e grava | Fale e veja a mensagem "Gravação concluída" |
| 4 | Reconhecimento e tradução | Imprima "Você disse" e "Tradução" |
| 5 | Pontos, erros e game over | Erre 3 vezes de propósito: o jogo acaba? |

**Dicas:**
- Leia o erro no terminal: a **última linha** diz o que deu errado e em qual linha.
- Cuidado com o **recuo** (indentação): o código dentro do `for` e do `try` precisa estar alinhado.
- Use o exemplo como guia, mas coloque **suas palavras e suas mensagens**.

---

## 6. Problemas comuns

| Problema | Solução |
|---|---|
| Erro de áudio ou o script trava | Feche programas que usam o microfone (Zoom, Meet) e rode de novo |
| A fala quase nunca é reconhecida | Fale perto do microfone, em ambiente silencioso, logo após "Fale agora..." |
| `ModuleNotFoundError` | A biblioteca não foi instalada nesse Python: rode o `pip install` no terminal da própria IDE |
| Erro no `googletrans` | Instale a versão certa: `pip install googletrans==4.0.0rc1` |
| `Service error` | Confira sua internet e tente de novo |
| Mac: nada é gravado | Ajustes do Sistema → Privacidade e Segurança → Microfone → permita o Terminal/IDE |
| Linux: erro de PortAudio | `sudo apt install libportaudio2` |

---

## 7. Ideias para personalizar

- Trocar as palavras ou criar um **novo nível** (ex.: `"animais"`) no dicionário `words_by_level`.
- Mudar a quantidade de **vidas** com `max_errors`.
- Dar **mais tempo** para falar aumentando `duration`.
- Ignorar pontuação na comparação com `.strip(".,!? ")` em `recognised`.
- Mostrar a **porcentagem de acertos** no final: `score / len(word_list)`.
- Praticar **outro idioma**: troque `dest="en"` e `language="en"` por `"es"` (espanhol).
- Deixar as mensagens mais divertidas, com emojis.

> Primeiro faça o jogo funcionar igual ao exemplo. Depois comece a personalizar.

---

## Checklist final

- [ ] O jogo roda do começo ao fim sem erros
- [ ] Valida o nível digitado
- [ ] Grava, reconhece e traduz a palavra
- [ ] Conta pontos e erros corretamente
- [ ] Termina com **Game over** ao atingir o limite de erros
- [ ] Mostra a pontuação no final
