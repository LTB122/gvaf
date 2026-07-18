import sounddevice as sd
import numpy as np
import time
from pedalboard import Pedalboard, Reverb, Chorus

# --- システム設定 (Cấu hình hệ thống) ---
SAMPLE_RATE = 44100
BLOCK_SIZE = 2048  # ソフトウェアが処理できるようにバッファサイズを少し増やす (~46ms)
CHANNELS = 1

# --- 時間設定 (Cấu hình thời gian) ---
STAGE_1_DURATION = 10.0  
STAGE_2_DURATION = 15.0  

# コーラス（声を太く・温かくする）とリバーブ（残響）を使用
# これらのフィルターはリアルタイムで非常に安定しており、音切れがない
board = Pedalboard([
    Chorus(rate_hz=1.0, depth=0.1, centre_delay_ms=7.0, feedback=0.1, mix=0.5),
    Reverb(room_size=0.2, wet_level=0.2)
])

print("GVAFシステムを起動しています... (Đang khởi động hệ thống GVAF...)")
start_time = time.time()

def process_audio(indata, outdata, frames, time_info, status):
    current_time = time.time() - start_time
    
    if current_time < STAGE_1_DURATION:
        ratio = 1.0  
    elif current_time < STAGE_1_DURATION + STAGE_2_DURATION:
        elapsed = current_time - STAGE_1_DURATION
        ratio = 1.0 - (elapsed / STAGE_2_DURATION)
    else:
        ratio = 0.0  

    # ratio = 0 の場合、元の声をそのまま出力する (Nếu ratio = 0, phát thẳng giọng gốc)
    if ratio <= 0.0:
        outdata[:] = indata
        return

    # --- 音切れを防ぐためのデータ正規化 (Chuẩn hoá dữ liệu để tránh nuốt âm) ---
    # Pedalboardがスムーズに読み込めるように、音声配列をC-contiguous形式に変換する
    audio_in = np.ascontiguousarray(indata.T)
    
    # モーフィングパラメータを直接更新（100%から0%へ徐々に減少）
    board[0].mix = 0.5 * ratio        # 声の太さを徐々に減らす
    board[1].room_size = 0.2 * ratio  # 残響を徐々に減らす
    board[1].wet_level = 0.2 * ratio

    # 音声処理を実行 (Chạy qua bộ xử lý âm thanh)
    audio_out = board(audio_in, SAMPLE_RATE, reset=False)
    audio_out_t = audio_out.T

    # 処理された音声をヘッドフォンに出力する (Đưa âm thanh đã xử lý ra tai nghe)
    out_length = audio_out_t.shape[0]
    if out_length == frames:
        outdata[:] = audio_out_t
    elif out_length < frames:
        outdata[:out_length] = audio_out_t
        outdata[out_length:] = 0
    else:
        outdata[:] = audio_out_t[:frames]

# --- メインループ (Vòng lặp chính) ---
try:
    with sd.Stream(channels=CHANNELS, samplerate=SAMPLE_RATE, 
                   blocksize=BLOCK_SIZE, callback=process_audio):
        
        print("\n--- 開始 (START) ---")
        print("🎤 録音中... ヘッドフォンを着用して、文章を声に出して読んでください！")
        print("   (Đang thu âm... Hãy đeo tai nghe và đọc to một đoạn văn nhé!)\n")
        
        print("[フェーズ 1: TARGET VOICE] - 太く響く声 (10秒)")
        time.sleep(STAGE_1_DURATION)
        
        print("\n[フェーズ 2: STEPWISE MORPHING] - 実際の声へ徐々に変化 (15秒)")
        time.sleep(STAGE_2_DURATION)
        
        print("\n[フェーズ 3: REAL VOICE] - これはあなたの100%オリジナルの声です！")
        time.sleep(10.0)
        
        print("\nテスト完了！ (Hoàn tất bài test!)")
        
except KeyboardInterrupt:
    print("\n強制終了されました。(Đã dừng đột ngột.)")
except Exception as e:
    print(f"\nエラーが発生しました (Lỗi): {e}")