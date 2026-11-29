#******************************* Importing Libraries *******************************
import pymupdf
from pathlib import Path
from config import IMAGES_DIR, BOOK_PATH


#******************************* Function of Creating Images *******************************

def make_images_of_text(pdf_path, images_path):

    # Create images folder
    images_folder = Path(images_path)
    images_folder.mkdir(parents=True, exist_ok=True)

    # Open PDF
    doc = pymupdf.open(pdf_path)

    # Image quality
    zoom = 2
    matrix = pymupdf.Matrix(zoom, zoom)

    for page_number, page in enumerate(doc, start=1):

        pix = page.get_pixmap(
            matrix=matrix,
            alpha=False
        )

        # Create output path for each page
        output_path = images_folder / f"page_{page_number}.png"

        # Save image
        pix.save(str(output_path))

    doc.close()

    print(f"Successfully created images in: {images_folder}")

    return images_folder


#******************************* Trying Function *******************************

images_folder = make_images_of_text(
    pdf_path=BOOK_PATH,
    images_path=IMAGES_DIR
)
