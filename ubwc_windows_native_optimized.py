#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UBWC Image Converter - Convert Qualcomm UBWC format to BMP
Supports UBWC_NV12 and UBWC_TP10 formats
For usage instructions, see README.md
"""

import os
import sys
import subprocess
import re
import math
import time
import numpy as np
import cv2
from pathlib import Path

# ================= 配置区 =================
WORK_DIR = r"C:\Users\ASUS05\Desktop\1230awb\camera"  # 默认路径，留空则每次询问
OUTPUT_DIR_NAME = "Saved_Output"
DEVICE_DIR = "/data/local/tmp/"
TOOL_PATH = "/vendor/bin/ubwcconvert"
ADB_BIN = "adb"
MIN_FILE_SIZE = 1024  # 最小文件大小（字节），过滤空文件
VERBOSE = False  # 详细模式：True=显示所有调试信息，False=简洁输出
# =========================================

def adb_run(cmd, show_error=True):
    """执行ADB命令"""
    full_cmd = f"{ADB_BIN} {cmd}"
    res = subprocess.run(full_cmd, shell=True, stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE, text=True)
    return res.returncode, res.stdout, res.stderr

def get_work_directory():
    """获取工作目录：拖拽 > 默认 > 手动输入"""
    # 1. 命令行参数（拖拽）
    if len(sys.argv) > 1:
        drag_path = sys.argv[1].strip('"').strip("'")
        if os.path.isdir(drag_path):
            print(f"📂 使用拖拽路径: {drag_path}")
            return drag_path
        print(f"⚠️  拖拽路径无效: {drag_path}")

    # 2. 默认路径
    if WORK_DIR and os.path.exists(WORK_DIR):
        use_default = input(f"使用默认路径?\n{WORK_DIR}\n[Y/n]: ").strip().lower()
        if use_default in ['', 'y', 'yes']:
            return WORK_DIR

    # 3. 手动输入
    while True:
        print("\n请输入 UBWC 文件所在目录（支持拖拽）:")
        user_input = input("路径: ").strip('"').strip("'").strip()
        if os.path.isdir(user_input):
            return user_input
        print("❌ 路径无效")

def get_aligned_size(width, height, format_type='NV12'):
    """计算对齐后的尺寸"""
    stride = math.ceil(width / (192 if format_type == 'TP10' else 128)) * (192 if format_type == 'TP10' else 128)
    scanline = math.ceil(height / 32) * 32
    return stride, scanline

def nv12_to_bmp(yuv_path, align_w, align_h, real_w, real_h, out_path):
    """NV12 YUV 转 BMP"""
    try:
        if VERBOSE:
            print(f"   🔄 转换: {align_w}x{align_h} → {real_w}x{real_h}")

        # 读取并检查
        raw_data = np.fromfile(yuv_path, dtype=np.uint8)
        expected_size = int(align_w * align_h * 1.5)

        if len(raw_data) != expected_size and VERBOSE:
            print(f"   ⚠️  文件大小: {len(raw_data)} (期望: {expected_size})")

        # Reshape & 颜色转换
        yuv_mat = raw_data.reshape((int(align_h * 1.5), align_w))
        bgr_img = cv2.cvtColor(yuv_mat, cv2.COLOR_YUV2BGR_NV12)

        # 裁剪（确保偶数尺寸）
        real_w_even = real_w if real_w % 2 == 0 else real_w - 2
        real_h_even = real_h if real_h % 2 == 0 else real_h - 2
        final_img = bgr_img[0:real_h_even, 0:real_w_even]

        # 保存
        if cv2.imwrite(out_path, final_img):
            print(f"   ✅ {Path(out_path).name}")
            return True
        else:
            print(f"   ❌ 保存失败")
            return False

    except Exception as e:
        print(f"   ❌ 转换错误: {e}")
        if VERBOSE:
            import traceback
            traceback.print_exc()
        return False

def process_files(work_dir):
    """处理所有UBWC文件"""
    os.chdir(work_dir)

    # 检查ADB连接
    code, out, _ = adb_run("devices")
    if "device\n" not in out and "device\r" not in out:
        print("❌ 设备未连接")
        input("按 Enter 退出...")
        return

    # Root权限
    adb_run("root", show_error=False)
    adb_run("remount", show_error=False)

    # 收集文件
    nv12_files = [(f, 'UBWC_NV12') for f in os.listdir('.') if f.endswith('.UBWCNV12')]
    tp10_files = [(f, 'UBWC_TP10') for f in os.listdir('.') if f.endswith('.UBWCTP10')]
    all_files = nv12_files + tp10_files

    if not all_files:
        print("❌ 未找到 UBWC 文件")
        input("按 Enter 退出...")
        return

    # 创建输出目录
    output_dir = Path(OUTPUT_DIR_NAME)
    output_dir.mkdir(exist_ok=True)

    print(f"\n🔍 找到 {len(all_files)} 个文件 (NV12:{len(nv12_files)} TP10:{len(tp10_files)})\n")

    # 处理每个文件
    success_count = 0
    for idx, (filename, format_type) in enumerate(all_files, 1):
        print(f"[{idx}/{len(all_files)}] {format_type}: {filename}")

        # 检查文件大小
        if os.path.getsize(filename) < MIN_FILE_SIZE:
            print(f"   ⚠️  文件太小，跳过")
            continue

        # 解析尺寸
        match = re.search(r"_w\[(\d+)\]_h\[(\d+)\]", filename)
        if not match:
            print(f"   ⚠️  无尺寸信息，跳过")
            continue

        w_orig, h_orig = int(match.group(1)), int(match.group(2))
        fmt_align = 'TP10' if format_type == 'UBWC_TP10' else 'NV12'
        w_align, h_align = get_aligned_size(w_orig, h_orig, fmt_align)

        # 文件路径
        yuv_file = output_dir / f"{filename}.yuv"
        bmp_file = output_dir / f"{filename}.bmp"

        device_in = f"{DEVICE_DIR}temp_in.ubwc"
        device_out = f"{DEVICE_DIR}temp_out.yuv"

        # Push → Convert → Pull
        adb_run(f'push "{os.path.abspath(filename)}" {device_in}', show_error=False)

        convert_cmd = f"shell {TOOL_PATH} {device_in} {device_out} {w_align} {h_align} {format_type}"
        code, out, _ = adb_run(convert_cmd)

        if "Error" in out or "Invalid" in out:
            print(f"   ⚠️  转换失败: {out.strip()[:80]}")
            continue

        time.sleep(0.05)  # 短暂延迟
        adb_run(f'pull {device_out} "{yuv_file}"', show_error=False)

        # YUV → BMP
        if yuv_file.exists() and yuv_file.stat().st_size >= MIN_FILE_SIZE:
            if nv12_to_bmp(str(yuv_file), w_align, h_align, w_orig, h_orig, str(bmp_file)):
                success_count += 1
        else:
            print(f"   ⚠️  YUV文件无效")

        # 清理设备临时文件
        adb_run(f"shell rm {device_in} {device_out}", show_error=False)

    print(f"\n🎉 完成! 成功转换 {success_count}/{len(all_files)} 个文件")
    print(f"📁 输出目录: {output_dir.absolute()}")
    input("\n按 Enter 退出...")

def main():
    """主入口"""
    try:
        work_dir = get_work_directory()
        print(f"\n📂 工作目录: {work_dir}\n")
        process_files(work_dir)
    except KeyboardInterrupt:
        print("\n\n⚠️  用户中断")
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        if VERBOSE:
            import traceback
            traceback.print_exc()
        input("\n按 Enter 退出...")

if __name__ == "__main__":
    main()
