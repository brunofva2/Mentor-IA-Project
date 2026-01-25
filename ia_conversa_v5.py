import os
import whisper
import kokoro_onnx
import requests
import sounddevice as sd
import numpy as np
import keyboard
import json
import re
import time
from scipy.io.wavfile import write

# 📍 DIRETÓRIOS OBRIGATÓRIOS (Configuração Disco D:)
os.environ["PHONEMIZER_ESPEAK_DATA"] = r"C:\Program Files\eSpeak NG\espeak-ng-data"
os.environ["PHONEMIZER_ESPEAK_LIBRARY"] = r"C:\Program Files\eSpeak NG\libespeak-ng.dll"
os.chdir(r"D:\IA_Assistente")

def carregar_ia():
    print("🚀 Dora v5.1 (Perfil Puro Corsair) na RTX 5070...")
    stt = whisper.load_model("small", device="cuda")
    tts = kokoro_onnx.Kokoro("kokoro-v1.0.fp16-gpu.onnx", "voices-v1.0.bin")
    tts.sess.set_providers([('CUDAExecutionProvider', {'device_id': 0})])
    return stt, tts

def detectar_interrupcao(threshold=0.4):
    try:
        audio_chunk = sd.rec(int(1600), samplerate=16000, channels=1, dtype='float32')
        sd.wait()
        volume = np.linalg.norm(audio_chunk) / np.sqrt(len(audio_chunk))
        return volume > threshold
    except: return False

def falar_limpo(tts, texto, idioma):
    if not texto.strip() or len(texto.strip()) < 2: return False
    texto_limpo = re.sub(r'[*#\-_]', '', texto).strip()
    config = {"pt": ("pf_dora", "pt-br"), "en": ("af_bella", "en-us")}
    voz, lng = config[idioma]
    
    try:
        samples, sr = tts.create(texto_limpo, voice=voz, speed=1.0, lang=lng)
        samples = samples.astype(np.float32) 
        sd.play(samples, sr)
        inicio_fala = time.time()
        
        while sd.get_stream().active:
            # 📍 REGRA: Imunidade de 4 segundos antes de ouvir interrupção
            if (time.time() - inicio_fala) > 4.0:
                if detectar_interrupcao(threshold=0.5) or keyboard.is_pressed('end'):
                    sd.stop()
                    return True
            if keyboard.is_pressed('end'):
                sd.stop()
                return True
            time.sleep(0.01)
    except: pass
    return False

def ouvir_com_status(stt_model, idioma_atual):
    fs = 16000
    bloco_segundos = 0.5
    silencio_maximo = 3.0 # 📍 ESPERA 3s de silêncio para fechar o mic
    threshold_voz = 0.08 # Calibrado para o Corsair Virtuoso
    
    print(f"\r🎤 [ESCUTANDO...] ", end="", flush=True)
    
    audio_total = []
    tempo_silencio = 0.0
    falou_algo = False

    while True:
        bloco = sd.rec(int(bloco_segundos * fs), samplerate=fs, channels=1, dtype='float32')
        sd.wait()
        audio_total.append(bloco)
        
        volume = np.max(np.abs(bloco))
        
        if volume > threshold_voz: 
            tempo_silencio = 0.0
            falou_algo = True
        else:
            if falou_algo: tempo_silencio += bloco_segundos
        
        if falou_algo and tempo_silencio >= silencio_maximo: break
        if not falou_algo and len(audio_total) > 20:
            print(f"\r⚪ [AGUARDANDO] ", end="", flush=True)
            return ""

    print(f"\r🧠 [TRADUZINDO...]  ", end="", flush=True)
    audio_final = np.concatenate(audio_total, axis=0)
    
    # Normalização leve de pico (evita distorção)
    peak = np.max(np.abs(audio_final))
    if peak > 0:
        audio_final = audio_final / peak * 0.9
        
    write("temp_audio.wav", fs, audio_final.astype(np.float32))
    
    # 📍 TRANSCRIPÇÃO PURA EM PT-BR
    result = stt_model.transcribe(
        "temp_audio.wav", 
        language="pt", 
        temperature=0.0
    )
    
    texto = result["text"].strip()
    if texto:
        print(f"\r👤 Você: {texto}")
    return texto

def pensar_e_falar_stream(prompt, tts, idioma):
    url = "http://localhost:11434/api/generate"
    payload = {"model": "dora", "prompt": prompt, "stream": True}
    texto_acumulado = ""
    linhas_contadas = 0
    print("🤖 Dora: ", end="", flush=True)
    
    try:
        with requests.post(url, json=payload, stream=True) as r:
            for line in r.iter_lines():
                if line:
                    chunk = json.loads(line)
                    palavra = chunk.get('response', '')
                    print(palavra, end="", flush=True)
                    texto_acumulado += palavra
                    if "\n" in palavra: linhas_contadas += 1
                    
                    # 📍 FLUIDEZ: Só fala após 4 linhas E pontuação
                    if linhas_contadas >= 4 and palavra in [".", "!", "?", ":"]:
                        cortou = falar_limpo(tts, texto_acumulado, idioma)
                        texto_acumulado = ""
                        linhas_contadas = 0
                        if cortou: return True
            
            # Fala o restante da resposta ao terminar o stream
            if texto_acumulado.strip():
                falar_limpo(tts, texto_acumulado, idioma)
    except: print("\n❌ Erro no Ollama.")
    print("") 
    return False

def loop():
    stt, tts = carregar_ia()
    idioma_atual = "pt"
    dormindo = False
    print("\n✅ DORA v5.1 - PRONTA")

    while True:
        if dormindo:
            # Acorda com Espaço
            if keyboard.is_pressed('space'):
                dormindo = False
                falar_limpo(tts, "Opa, estou de volta.", "pt")
            time.sleep(0.1)
            continue

        pergunta = ouvir_com_status(stt, idioma_atual)
        if not pergunta or len(pergunta) < 3: continue
        
        # Comandos de Voz nativos
        if "pode descansar" in pergunta.lower() or "vá dormir" in pergunta.lower():
            falar_limpo(tts, "Até mais! Me chame apertando espaço.", "pt")
            dormindo = True
            continue

        if "trocar para inglês" in pergunta.lower():
            idioma_atual = "en"
            falar_limpo(tts, "OK, let's speak English.", "en")
            continue

        pensar_e_falar_stream(pergunta, tts, idioma_atual)

if __name__ == "__main__":
    loop()