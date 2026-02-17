# custom_nodes/jay_first_nodes/jay_grain.py

import torch

class JayFilmGrain:
    """
    ComfyUI IMAGE tensor shape: [B, H, W, C], float32, range 0..1
    This node adds film-like grain with optional luma-dependent weighting.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                # overall grain strength
                "strength": ("FLOAT", {"default": 0.08, "min": 0.0, "max": 1.0, "step": 0.005}),
                # grain size: 1.0 = native pixels, >1.0 = chunkier grain
                "grain_size": ("FLOAT", {"default": 1.5, "min": 0.5, "max": 8.0, "step": 0.1}),
                # how much grain depends on luminance (0 = uniform, 1 = stronger in mids/shadows)
                "luma_weight": ("FLOAT", {"default": 0.6, "min": 0.0, "max": 1.0, "step": 0.05}),
                # monochrome grain is typical for film scans; set False for subtle chroma grain
                "monochrome": ("BOOLEAN", {"default": True}),
                # deterministic grain for matching across renders
                "seed": ("INT", {"default": 1234, "min": 0, "max": 2**31 - 1}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "apply"
    CATEGORY = "Jay/Plate"

    def apply(self, image, strength, grain_size, luma_weight, monochrome, seed):
        """
        Returns: (IMAGE,)
        """
        # Ensure float
        x = image
        if x.dtype != torch.float32:
            x = x.float()

        b, h, w, c = x.shape
        device = x.device

        # --- Build grain noise at lower resolution then upscale for "grain_size" control ---
        # If grain_size=1 -> noise at full res
        # If grain_size>1 -> noise at lower res then upsample => chunkier grain
        gs = float(grain_size)
        nh = max(1, int(h / gs))
        nw = max(1, int(w / gs))

        # Seeded generator (deterministic)
        g = torch.Generator(device=device)
        g.manual_seed(int(seed))

        if monochrome:
            noise = torch.randn((b, nh, nw, 1), generator=g, device=device, dtype=torch.float32)
            noise = noise.expand(b, nh, nw, c)
        else:
            noise = torch.randn((b, nh, nw, c), generator=g, device=device, dtype=torch.float32)

        # Upsample to full res (bilinear)
        # torch expects NCHW for interpolate
        noise_nchw = noise.permute(0, 3, 1, 2)  # B C H W
        noise_up = torch.nn.functional.interpolate(
            noise_nchw, size=(h, w), mode="bilinear", align_corners=False
        ).permute(0, 2, 3, 1)  # back to BHWC

        # Normalize noise to roughly [-1, 1] with stable scale
        noise_up = noise_up / (noise_up.std(dim=(1, 2, 3), keepdim=True) + 1e-6)

        # --- Luma weighting (optional) ---
        # Compute luminance in Rec.709 coefficients (ok for preview space)
        # If you're in linear/ACEScg later, we’ll replace this with proper weighting.
        luma = (0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2]).unsqueeze(-1)  # B H W 1

        # Weight: stronger grain in darker/midtone regions (film-like)
        # weight curve says: weight ~ (1 - luma)^p, blended with uniform
        p = 1.25
        dark_weight = (1.0 - luma).clamp(0.0, 1.0) ** p
        weight = (1.0 - luma_weight) + luma_weight * dark_weight  # B H W 1
        weight = weight.expand_as(x)

        # Apply grain
        y = x + (strength * weight) * noise_up

        # Clamp to valid image range for ComfyUI IMAGE
        y = y.clamp(0.0, 1.0)
        return (y,)
