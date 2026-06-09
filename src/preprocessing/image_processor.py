"""Image preprocessing functions — simplified for Gemini API."""

import io
from PIL import Image
from typing import Optional, Tuple


def prepare_image_for_api(image: Image.Image) -> Tuple[Optional[bytes], str]:
    """Convert a PIL Image to bytes suitable for the Gemini API.

    Handles format conversion (RGBA → RGB), and outputs JPEG bytes
    for efficient API transfer.

    Args:
        image: PIL Image object

    Returns:
        Tuple of (image_bytes, mime_type) or (None, "") on failure
    """
    try:
        # Convert RGBA/palette to RGB
        if image.mode in ("RGBA", "P", "LA"):
            image = image.convert("RGB")
        elif image.mode == "L":
            image = image.convert("RGB")

        # Encode as JPEG for efficient transfer (good quality)
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=92)
        image_bytes = buffer.getvalue()

        return image_bytes, "image/jpeg"

    except Exception as e:
        return None, ""


def get_image_info(image: Image.Image) -> dict:
    """Extract basic metadata from a PIL Image.

    Args:
        image: PIL Image object

    Returns:
        Dictionary with image metadata
    """
    return {
        "format": image.format or "Unknown",
        "mode": image.mode,
        "size": image.size,
        "width": image.size[0],
        "height": image.size[1],
    }
