import numpy as np

def zero_pad_image(img, pad_width):
    """
    Add zero padding around a grayscale image.
    
    Args:
        img: 2D list or numpy array of pixel values
        pad_width: integer number of pixels to pad on each side
    
    Returns:
        Padded image as 2D list with integer values,
        or -1 if input is invalid
    """
    # Write your code here
    try:
        img = np.array(img)
    except ValueError:
        return -1
    
    if img.ndim != 2 or img.size == 0:
        return -1
    if not isinstance(pad_width, (int, np.integer)) or pad_width < 0:
        return -1
    
    h, w = img.shape
    out = np.zeros((h + 2 * pad_width, w + 2 * pad_width), dtype=int)
    out[pad_width:pad_width + h, pad_width:pad_width + w] = img

    return out.tolist()
