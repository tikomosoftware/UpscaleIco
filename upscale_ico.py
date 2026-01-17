"""
ICO アップスケールスクリプト

このスクリプトは、ICOファイルを512x512ピクセルのPNG画像にアップスケールします。
2種類の補間方法で出力を行い、用途に応じた画像を生成します。

機能:
    - ICOファイルを512x512のPNGに拡大
    - Lanczos補間による高品質なアップスケール（通常画像向け）
    - 最近傍補間によるアップスケール（ドット絵・ピクセルアート向け）
    - 透明度（アルファチャンネル）を保持

使用方法:
    方法1: ドラッグ＆ドロップ（推奨）
        run_upscale.bat にICOファイルをドラッグ＆ドロップ

    方法2: コマンドライン
        python upscale_ico.py <ICOファイルのパス>

    例:
        python upscale_ico.py icon.ico

出力ファイル:
    - {元のファイル名}_512.png      : Lanczos補間（滑らかな拡大）
    - {元のファイル名}_dot_512.png  : 最近傍補間（ドット絵維持）

動作環境:
    - Python 3.9以上
    - Pillow（PIL）ライブラリが必要

依存パッケージのインストール:
    pip install Pillow
"""

import sys
import os
from PIL import Image


def upscale_ico(input_path):
    """単一のICOファイルをアップスケールする"""
    
    if not os.path.exists(input_path):
        print(f"エラー: ファイルが見つかりません - {input_path}")
        return
    
    # ICOファイルかどうか確認
    if not input_path.lower().endswith('.ico'):
        print(f"エラー: ICOファイルではありません - {input_path}")
        return

    try:
        print(f"処理中: {input_path}")
        
        # 画像を開く
        with Image.open(input_path) as img:
            # 透明度を保持するためにRGBAに変換
            img = img.convert("RGBA")
            
            # 出力ファイル名を生成
            base_name = os.path.splitext(input_path)[0]
            
            # 高品質のためにLanczosリサンプリングで512x512にリサイズ
            upscaled_img = img.resize((512, 512), resample=Image.Resampling.LANCZOS)
            output_path = f"{base_name}_512.png"
            upscaled_img.save(output_path, format='PNG')
            print(f"保存しました: {output_path}")

            # ピクセルアートのアップスケール（最近傍補間）
            upscaled_dot = img.resize((512, 512), resample=Image.Resampling.NEAREST)
            output_dot_path = f"{base_name}_dot_512.png"
            upscaled_dot.save(output_dot_path, format='PNG')
            print(f"ドット絵維持で保存しました: {output_dot_path}")
            
    except Exception as e:
        print(f"エラーが発生しました: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("使用法: python upscale_ico.py <ICOファイルのパス>")
        print("または run_upscale.bat にICOファイルをドラッグ＆ドロップしてください。")
    else:
        input_file = sys.argv[1]
        upscale_ico(input_file)
