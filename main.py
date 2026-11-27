"""
Speak Right - jogo fonético em inglês

O jogo mostra uma palavra em PORTUGUÊS.
Você deve FALAR a tradução dela em INGLÊS.
O programa grava sua voz, transforma em texto e compara com a tradução correta.

Regras:
- Acertou: +1 ponto
- Errou ou não foi entendido: +1 erro
- Com 3 erros, o jogo termina
"""

# ============================================================
# 1) IMPORTAÇÕES
# ============================================================
import sounddevice as sd             # grava o áudio do microfone
import scipy.io.wavfile as wav       # salva a gravação em um arquivo .wav
import speech_recognition as sr      # transforma áudio em texto
from googletrans import Translator   # traduz texto de um idioma para outro
import random                        # embaralha as palavras
import time                          # faz pausas (time.sleep)

# ============================================================
# 2) CONFIGURAÇÕES
# ============================================================
sample_rate = 44100   # qualidade da gravação (padrão para áudio)
duration = 4          # quantos segundos você tem para falar
max_errors = 3        # limite de erros antes do "Game over"
score = 0             # pontos (começa em 0)
errors = 0            # erros (começa em 0)

# ============================================================
# 3) PALAVRAS POR NÍVEL
# Dicionário: chave = nível, valor = lista de palavras
# ============================================================
words_by_level = {
    "fácil": ["gato", "cachorro", "maçã", "leite", "sol"],
    "médio": ["casa", "escola", "amigo", "janela", "amarelo"],
    "difícil": ["tecnologia", "universidade", "informação",
                "pronúncia", "imaginação"],
}

# ============================================================
# 4) ESCOLHA DA DIFICULDADE
# ============================================================
print("Bem-vindo ao jogo 'Speak Right'!")
print("Escolha o seu nível de dificuldade: fácil / médio / difícil")

# .strip() tira espaços extras e .lower() deixa tudo em minúsculo
level = input(">>> ").strip().lower()

# Repete a pergunta ENQUANTO o nível digitado não existir no dicionário
while level not in words_by_level:
    print("Nível não encontrado. Tente novamente.")
    level = input(">>> ").strip().lower()

# Pega a lista de palavras do nível escolhido e embaralha a ordem
word_list = words_by_level[level]
random.shuffle(word_list)

print(f"\nNível de dificuldade: {level.capitalize()}")
print("Você verá uma palavra em português. "
      "Tente pronunciar a tradução dela em inglês.")
time.sleep(2)  # espera 2 segundos para dar tempo de ler

# ============================================================
# 5) FERRAMENTAS (criadas uma única vez, antes do loop)
# ============================================================
recognizer = sr.Recognizer()   # reconhece a fala
translator = Translator()      # traduz as palavras

# ============================================================
# 6) LOOP PRINCIPAL: uma rodada para cada palavra
# ============================================================
for word in word_list:
    print(f"\nWord: {word}")

    # --- 6.1) Gravar a fala (igual à aula anterior) ---
    print("Fale agora...")
    recording = sd.rec(int(duration * sample_rate),
                       samplerate=sample_rate,
                       channels=1, dtype="int16")
    sd.wait()                                        # espera a gravação terminar
    wav.write("output.wav", sample_rate, recording)  # salva em arquivo
    print("Gravação concluída, reconhecendo...")

    # try: tenta executar. Se der erro, vai para os "except" abaixo
    try:
        # --- 6.2) Reconhecer o que foi falado (agora em INGLÊS) ---
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)

        recognised = recognizer.recognize_google(audio, language="en").lower()
        print("Você disse:", recognised)

        # --- 6.3) Descobrir a resposta certa: traduzir PT -> EN ---
        # Se o googletrans falhar, pulamos a palavra sem descontar ponto
        try:
            translation = translator.translate(
                word, src="pt-BR", dest="en").text.lower()
        except Exception:
            print("Alguns problemas com o serviço de tradução. "
                  "Palavras estão sendo puladas sem que a "
                  "pontuação seja descontada.")
            continue  # vai direto para a próxima palavra

        print("Tradução:", translation)

        # --- 6.4) Comparar o que você falou com a resposta certa ---
        if recognised == translation:
            score += 1
            print("Correto! +1 ponto")
        else:
            errors += 1
            print(f"Não exatamente. Deveria ser: {translation}. "
                  f"Erros: {errors}/{max_errors}")

        # Se atingiu o limite de erros, encerra o loop com break
        if errors >= max_errors:
            print("\nGame over. You made 3 mistakes.")
            break

    # A fala não foi entendida pelo Google: conta como erro
    except sr.UnknownValueError:
        errors += 1
        print(f"Speech could not be recognised. Errors: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\nFim de jogo. Você cometeu 3 erros.")
            break

    # Problema com a internet ou com o serviço do Google
    except sr.RequestError as e:
        print(f"Service error: {e}")
        break

# ============================================================
# 7) RESULTADO FINAL (fora do loop: só roda quando o jogo acaba)
# ============================================================
print(f"\nParabéns! Sua pontuação é: {score}")
