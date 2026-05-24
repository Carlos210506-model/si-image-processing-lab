from PIL import Image, ImageFilter, ImageDraw


def process_image(
    input_path: str,
    output_path: str,
    rotation_angle: int,
    watermark_text: str
):

    image = Image.open(input_path)

    rotated = image.rotate(rotation_angle)

    filtered = rotated.filter(ImageFilter.EMBOSS)

    edges = filtered.filter(ImageFilter.FIND_EDGES)

    draw = ImageDraw.Draw(edges)

    draw.text((20, 20), watermark_text, fill="white")

    edges.save(output_path)

    return output_path