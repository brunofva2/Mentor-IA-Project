# 🤖 Dora IA — Assistente de Voz Avançada (v5.1)

![Status](https://img.shields.io/badge/Status-Est%C3%A1vel-brightgreen)
![LLM](https://img.shields.io/badge/Model-Llama%203.2%203B-purple)
![Voice](https://img.shields.io/badge/Voice-Multilingual-blue)
![GPU](https://img.shields.io/badge/GPU-RTX%205070-76b900)

A **Dora IA** é uma assistente pessoal de próxima geração que une a inteligência do **Llama 3.2 3B** com uma interface de voz **totalmente multilíngue**. Projetada para soberania digital, ela roda 100% offline, extraindo o potencial máximo da **RTX 5070** e do headset **Corsair Virtuoso SE**.

---

## 🌟 Destaques da Versão 5.1

### 🧠 O Cérebro: Llama 3.2 3B (Ollama)
O coração da Dora é o **Llama 3.2 3B**, escolhido por sua capacidade excepcional de raciocínio e velocidade em hardware local. 
* **Raciocínio Adaptativo:** Compreende nuances, mantém o contexto de conversas longas e executa comandos complexos.
* **Latência Zero:** Respostas instantâneas que permitem um diálogo fluido, sem as pausas comuns de IAs baseadas em nuvem.

### 🌐 Fluidez Multilíngue por Voz
Diferente de assistentes convencionais, a Dora foi otimizada para transições de idioma e compreensão fonética global:
* **Entendimento Universal:** Graças à integração com o Whisper Small via CUDA, ela processa múltiplos idiomas com precisão.
* **Voz Humana (Kokoro):** Síntese de voz com entonação natural que respeita as variações linguísticas, tornando-a uma verdadeira assistente poliglota.

---

## 📊 Especificações Técnicas

| Recurso | Configuração / Tecnologia | Objetivo |
| :--- | :--- | :--- |
| **Noise Gate** | `0.08` | Ignorar ruído de teclados mecânicos |
| **Paciência** | `3.0s` | Tempo de espera natural para resposta |
| **Processamento** | Blocos de 4 linhas | Redução drástica de latência na fala |
| **Validação** | Filtro de Contexto | Evitar alucinações por ruídos externos |

---

## 🧠 Arquitetura da Mente

### 🎤 Whisper Small (Ouvido Crítico)
* **Papel:** STT (Speech-to-Text). Rodando via **CUDA**, garante privacidade total e audição precisa.

### 🔊 Kokoro v1.0 (Voz com Alma)
* **Papel:** TTS (Text-to-Speech). Modelo ONNX com qualidade de estúdio que dá vida à inteligência do Llama.

---

## 🔧 Resolução de Problemas (Troubleshooting)

> **⚡ Conflitos de Kernel e CUDA:**
> Resolvemos a incompatibilidade inicial da RTX 5070 através da atualização do CUDA Toolkit e sincronização do `onnxruntime-gpu`.
>
> **🎙️ Sincronização Corsair Virtuoso:**
> Taxa de amostragem fixa em 16kHz para estabilidade total do buffer de áudio.

---

### 📅 Próximos Passos
- [ ] Implementar carregamento automático de configurações via JSON.
- [ ] Testar modelo **Whisper Medium** para precisão fonética superior.
