# UBWC Image Converter / UBWC 图像转换工具

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey.svg)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> 将高通（Qualcomm）平台的 UBWC 压缩图像转换为标准 BMP 无损格式

[English](#english) | [中文](#中文)

---

## English

### Overview

A Python tool to convert Qualcomm's proprietary UBWC (Universal Bandwidth Compression) image format to standard BMP format. This tool requires a Qualcomm-powered Android device with root access.

### Features

- ✅ Support UBWC_NV12 (8-bit) format
- ✅ Support UBWC_TP10 (10-bit) format
- ✅ Lossless BMP output
- ✅ Automatic padding cropping
- ✅ Batch processing
- ✅ Drag-and-drop support

### Requirements

**Hardware:**
- Qualcomm-powered Android device
- USB cable
- Root access

**Software:**
- Python 3.6+
- ADB (Android Debug Bridge)
- Device must have `/vendor/bin/ubwcconvert` tool

**Python Dependencies:**
```bash
pip install numpy opencv-python
```

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/QcomUbwcconvert.git
cd QcomUbwcconvert

# Install dependencies
pip install -r requirements.txt
```

### Usage

**Method 1: Drag and Drop (Recommended)**
1. Drag the folder containing `.UBWCNV12` or `.UBWCTP10` files
2. Drop onto `ubwc_windows_native_optimized.py`
3. Wait for completion

**Method 2: Double-click**
1. Double-click `ubwc_windows_native_optimized.py`
2. Follow the prompts
3. Wait for completion

**Method 3: Command Line**
```bash
# Use default path
python ubwc_windows_native_optimized.py

# Specify path
python ubwc_windows_native_optimized.py "C:\path\to\ubwc\files"
```

### Output

- **Output Directory**: `Saved_Output` (created in input directory)
- **Output Format**: BMP (lossless)
- **File Naming**: `original_filename.bmp`

### Configuration

Edit the configuration section at the top of the script:

```python
WORK_DIR = r"C:\your\default\path"  # Default working directory
VERBOSE = False                      # True for detailed output
MIN_FILE_SIZE = 1024                 # Minimum file size in bytes
```

### Technical Details

**UBWC Format:**
- UBWC = Universal Bandwidth Compression
- Qualcomm proprietary image compression
- Requires hardware decoder on device

**Alignment Rules:**
- **NV12**: Width aligned to 128, Height aligned to 32
- **TP10**: Width aligned to 192, Height aligned to 32

**Conversion Pipeline:**
```
UBWC File → [ADB Push] → Device
         ↓
    ubwcconvert decompress
         ↓
   Standard NV12 YUV
         ↓
   [ADB Pull] → PC
         ↓
   Python + OpenCV
         ↓
   Crop + Convert
         ↓
      BMP Image
```

### Troubleshooting

| Issue | Solution |
|-------|----------|
| "Device not connected" | Check USB connection, run `adb devices` |
| "Conversion error" | Verify device has ubwcconvert tool |
| "Green image" | Source file may be corrupted |
| Need debugging | Set `VERBOSE = True` |

### Performance

- **Speed**: ~1-3 seconds per image (depends on size & USB speed)
- **Supported Sizes**: Any size (auto-aligned)
- **Batch Processing**: Automatic

### License

MIT License - See [LICENSE](LICENSE) file for details

### Contributing

Issues and Pull Requests are welcome!

### Acknowledgments

- Built for Qualcomm platform debugging
- Uses OpenCV for image processing

---

## 中文

### 概述

一个用于将高通专有的 UBWC（通用带宽压缩）图像格式转换为标准 BMP 格式的 Python 工具。需要一台具有 Root 权限的高通平台 Android 设备。

### 功能特性

- ✅ 支持 UBWC_NV12 (8-bit) 格式
- ✅ 支持 UBWC_TP10 (10-bit) 格式
- ✅ 输出 BMP 无损图片
- ✅ 自动裁剪 padding 区域
- ✅ 批量处理多个文件
- ✅ 支持拖拽操作

### 前提条件

**硬件要求：**
- 高通平台 Android 设备
- USB 数据线
- Root 权限

**软件要求：**
- Python 3.6+
- ADB 工具
- 设备上的 `/vendor/bin/ubwcconvert` 工具

**Python 依赖：**
```bash
pip install numpy opencv-python
```

### 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/QcomUbwcconvert.git
cd QcomUbwcconvert

# 安装依赖
pip install -r requirements.txt
```

### 使用方法

**方式1: 拖拽使用（推荐）**
1. 将包含 `.UBWCNV12` 或 `.UBWCTP10` 文件的文件夹
2. 拖到 `ubwc_windows_native_optimized.py` 上
3. 等待转换完成

**方式2: 双击运行**
1. 双击 `ubwc_windows_native_optimized.py`
2. 根据提示选择路径
3. 等待转换完成

**方式3: 命令行**
```bash
# 使用默认路径
python ubwc_windows_native_optimized.py

# 指定路径
python ubwc_windows_native_optimized.py "C:\path\to\ubwc\files"
```

### 输出说明

- **输出目录**: `Saved_Output`（在输入目录下自动创建）
- **输出格式**: BMP 无损图片
- **文件命名**: `原文件名.bmp`

### 配置选项

编辑脚本顶部的配置区：

```python
WORK_DIR = r"C:\your\default\path"  # 默认工作目录
VERBOSE = False                      # True=详细输出
MIN_FILE_SIZE = 1024                 # 最小文件大小（字节）
```

### 技术细节

**UBWC 格式：**
- UBWC = Universal Bandwidth Compression（通用带宽压缩）
- 高通专有的图像压缩格式
- 需要设备上的硬件解码器

**对齐规则：**
- **NV12**: 宽度对齐 128，高度对齐 32
- **TP10**: 宽度对齐 192，高度对齐 32

**转换流程：**
```
UBWC 文件 → [ADB Push] → 设备
         ↓
    ubwcconvert 解压
         ↓
   标准 NV12 YUV
         ↓
   [ADB Pull] → 电脑
         ↓
   Python + OpenCV
         ↓
   裁剪 + 转换
         ↓
      BMP 图片
```

### 常见问题

| 问题 | 解决方案 |
|------|---------|
| "设备未连接" | 检查 USB 连接，运行 `adb devices` |
| "转换报错" | 确认设备有 ubwcconvert 工具 |
| "全绿色图片" | 源文件可能损坏 |
| 需要调试 | 设置 `VERBOSE = True` |

### 性能参考

- **转换速度**: 约 1-3 秒/张（取决于图片大小和 USB 速度）
- **支持尺寸**: 任意尺寸（自动对齐）
- **批量处理**: 自动检测所有文件

### 许可证

MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

### 贡献

欢迎提交 Issue 和 Pull Request！

### 致谢

- 为高通平台调试而构建
- 使用 OpenCV 进行图像处理

---

## File Structure / 文件结构

```
QcomUbwcconvert/
├── ubwc_windows_native_optimized.py  # Main script (recommended) / 主程序（推荐）
├── ubwc_windows_native.py            # Legacy version / 旧版本
├── requirements.txt                   # Python dependencies / Python 依赖
├── README.md                          # This file / 本文件
└── LICENSE                            # MIT License / MIT 许可证
```

## Changelog / 更新日志

### v1.0.0 (2025-01-01)
- ✅ Initial release / 初始版本
- ✅ Support NV12 and TP10 formats / 支持 NV12 和 TP10 格式
- ✅ Auto cropping and alignment / 自动裁剪和对齐
- ✅ Batch processing / 批量处理

---

**Note / 注意**: This tool requires the `ubwcconvert` tool on Qualcomm devices and cannot work without it.

**注意**: 此工具依赖高通设备上的 `ubwcconvert` 工具，无法在没有该工具的设备上使用。
