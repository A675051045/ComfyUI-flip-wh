# flip_wh.py
class FlipWidthHeight:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "width": ("INT", {"default": 1024, "min": 64, "max": 4096, "step": 8}),
                "height": ("INT", {"default": 768, "min": 64, "max": 4096, "step": 8}),
                "flip": ("BOOLEAN", {
                    "default": False,
                    "label_on": " ˙Õº",
                    "label_off": "∫·Õº"
                }),
            }
        }

    RETURN_TYPES = ("INT", "INT")
    RETURN_NAMES = ("width_out", "height_out")
    FUNCTION = "execute"
    CATEGORY = "utils"

    def execute(self, width, height, flip):
        w_out = height if flip else width
        h_out = width if flip else height
        print(f"Flip W°¡H: {width}°¡{height} °˙ {w_out}°¡{h_out}")
        return (w_out, h_out)


NODE_CLASS_MAPPINGS = {
    "FlipWidthHeight": FlipWidthHeight
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "FlipWidthHeight": "Flip W°¡H"
}

print("ComfyUI-flip-wh º”‘ÿ≥…π¶£°")