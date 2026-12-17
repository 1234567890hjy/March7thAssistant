#!/usr/bin/env python3
"""把 PC 1920x1080 的差分宇宙识别素材缩放为 touch_720 (1280x720)。

用法（在 fork 仓库根目录执行）：
    python tools/make_touch_assets.py

输入:
    assets/images/screen/divergent_universe/*.png
    assets/images/screen/universe/*.png
    assets/images/zh_CN/base/*.png          (confirm 等公用按钮)
    assets/images/share/universe/*.png
输出:
    assets/touch_720/images/<同名相对路径>

注意: 缩放后必须用真机 720p 截图核对, 个别按钮需在 720p 下重新裁剪。
"""
from pathlib import Path
import cv2

SRC_ROOT = Path("assets/images")
DST_ROOT = Path("assets/touch_720/images")
SRC_W, SRC_H = 1920.0, 1080.0
DST_W, DST_H = 1280, 720

# 需要处理的子目录（差分宇宙链路实际引用到的）
SUBDIRS = [
    "screen/divergent_universe",
    "screen/universe",
    "zh_CN/base",
    "share/universe",
]


def main():
    if not SRC_ROOT.is_dir():
        raise SystemExit(f"找不到 {SRC_ROOT}，请在仓库根目录执行本脚本")
    total = 0
    for sub in SUBDIRS:
        src_dir = SRC_ROOT / sub
        if not src_dir.is_dir():
            print(f"[skip] {src_dir} 不存在")
            continue
        dst_dir = DST_ROOT / sub
        dst_dir.mkdir(parents=True, exist_ok=True)
        for png in sorted(src_dir.glob("*.png")):
            img = cv2.imread(str(png), cv2.IMREAD_UNCHANGED)
            if img is None:
                print(f"[warn] 读不出 {png}")
                continue
            # 等比缩放：长边对齐目标分辨率
            scale = min(DST_W / SRC_W, DST_H / SRC_H)
            out = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
            dst = dst_dir / png.name
            cv2.imwrite(str(dst), out)
            total += 1
            print(f"[ok] {png} -> {dst} {out.shape[1]}x{out.shape[0]}")
    print(f"\n完成，共处理 {total} 张素材。")
    print("下一步：用真机 720p 截图逐张核对模板匹配，必要时重新裁剪按钮区域。")


if __name__ == "__main__":
    main()
