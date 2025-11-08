# ComfyUI-flip-wh

**一键宽高反转节点**，横竖图切换只需点一下开关！

## 功能
- 输入：`width`、`height`、`flip` 开关
- 输出：自动交换宽高
- 开关显示：**横图 / 竖图**

## 安装
1. 下载 [ComfyUI-flip-wh.zip](链接)
2. ComfyUI Manager → Install via file
3. 重启

## 使用
```plaintext
[width] ──┐
          ├→ [Flip W×H] → width_out  → Latent Width
[height] ─┘              → height_out → Latent Height
[flip: 竖图]