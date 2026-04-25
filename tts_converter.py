# tts_converter.py

from gtts import gTTS
import os
import sys
import time

def read_lines(filepath):
    """テキストファイルを読み込み、空行を除いて返す"""
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def split_into_chunks(lines, chunk_size=10):
    """行をchunk_sizeごとに分割"""
    return [lines[i:i+chunk_size] for i in range(0, len(lines), chunk_size)]

def convert_chunk(text, index, output_dir):
    """1チャンクをMP3に変換して保存"""
    filename = f"output_{index+1:03d}.mp3"
    filepath = os.path.join(output_dir, filename)
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(filepath)
    return filepath

def text_to_speech(input_path, output_dir="output_audio", chunk_size=10):
    # 出力フォルダ作成
    os.makedirs(output_dir, exist_ok=True)

    print(f"読み込み中: {input_path}")
    lines = read_lines(input_path)
    total_lines = len(lines)
    print(f"合計 {total_lines} 行を {chunk_size} 行ずつ処理します")

    chunks = split_into_chunks(lines, chunk_size)
    total_chunks = len(chunks)
    print(f"生成するファイル数: {total_chunks} 個\n")

    for i, chunk in enumerate(chunks):
        text = " ".join(chunk)
        filepath = convert_chunk(text, i, output_dir)
        print(f"  [{i+1:03d}/{total_chunks}] 保存: {filepath}")
        time.sleep(1)  # ブロック回避のため1秒待機

    print(f"\n完了！　{total_chunks} 個のファイルを '{output_dir}/' に保存しました")

# --- 実行 ---
if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "output_audio"
    text_to_speech(input_file, output_dir)
