# Gradual Voice Adaptation Framework (GVAF) - Real-time Prototype

This repository contains a real-time audio processing prototype for the **Gradual Voice Adaptation Framework (GVAF)**.

The system demonstrates a novel Human-Computer Interaction (HCI) protocol designed to improve self-voice acceptance and reduce public speaking anxiety. It provides users with immediate auditory feedback, starting with a confidence-enhancing "Target Voice" and imperceptibly morphing back to their unaltered "Actual Voice".

## ⚠️ CRITICAL WARNING: HEADPHONES REQUIRED

**You MUST wear closed-back headphones or earphones before running this script.**
If you run this script using external speakers, the microphone will immediately pick up the output sound, creating a severe acoustic feedback loop (loud screeching noise) that could damage your speakers or hearing.

## 1. Prerequisites

Ensure you have **Python 3.7+** installed on your system.
You will need to install the following dependencies for real-time Digital Signal Processing (DSP) and audio I/O:

```bash
pip install numpy sounddevice pedalboard
```

*(Note: `pedalboard` is a high-performance audio processing library developed by Spotify).*

## 2. How to Run

1. Plug in your headphones and ensure your microphone is set as the default input device.
2. Open your terminal or command prompt in the project directory.
3. Execute the script:

```bash
python gvaf_prototype.py
```

4. Once the script starts, **begin reading a paragraph out loud continuously** for about 35 seconds to fully experience the auditory transition.

## 3. How It Works (The 3 Phases)

The prototype simulates a 35-second speech practice session divided into three sequential stages:

* **[Phase 1] Target Voice (0s - 10s):**
The system applies real-time DSP effects (Chorus and Reverb) to your voice. Your auditory feedback will sound slightly deeper, richer, and more authoritative. This phase is designed to trigger the Proteus Effect, helping you feel more relaxed and confident.
* **[Phase 2] Stepwise Morphing (10s - 25s):**
While you are speaking, the system gradually and linearly reduces the DSP effect parameters (mix, room size, wet level) down to 0%. The decay rate is calibrated to be imperceptible, preventing any disruption to your natural speaking rhythm.
* **[Phase 3] Real Voice (25s - 35s):**
The audio interpolation reaches 0%. You are now hearing your 100% unaltered actual voice. Because your physiological anxiety was reduced during the first two phases, you are expected to confront your real voice with significantly less discomfort.

## 4. Troubleshooting

* *Error*: `AttributeError: module 'numpy' has no attribute 'frombuffer'**`
* *Fix:* Some newer versions of NumPy (2.x) might conflict with the `sounddevice` C-API. Downgrade NumPy by running: `pip install "numpy<2"`

**Audio Stuttering or No Sound:**
* *Fix:* The `BLOCK_SIZE` in the script is set to `2048` to balance low latency (~46ms) and CPU load. If your audio stutters, try increasing it to `4096`.

## 5. Fast Setup with `uv` & `pyproject.toml` (Modern Approach)
This project uses `pyproject.toml` for modern dependency management. If you use [uv](https://github.com/astral-sh/uv), setting up and running the project takes only two commands:

```bash
# 1. Install dependencies (this automatically sets up the environment based on pyproject.toml)
uv add "numpy<2" sounddevice pedalboard

# 2. Run the prototype (no need to manually activate the virtual environment)
uv run gvaf_prototype.py
```