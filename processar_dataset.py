import json
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parent
NOTEBOOK_PATH = ROOT / "Detecção_e_Segmentação_de_Manchas_Solares (1).ipynb"
DATASET_DIR = ROOT / "dataset"
RESULTS_DIR = ROOT / "resultados"
IMAGE_EXTENSIONS = {".bmp", ".jpeg", ".jpg", ".png", ".tif", ".tiff", ".webp"}
IMAGE_PATH_TAG = "batch-image-path"


def display_result(value):
    if hasattr(value, "to_string"):
        print(value.to_string(index=False))
    else:
        print(value)


def load_notebook_cells():
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])
    image_path_cells = [
        cell
        for cell in cells
        if IMAGE_PATH_TAG in cell.get("metadata", {}).get("tags", [])
    ]
    if len(image_path_cells) != 1:
        raise ValueError(
            f"Esperava uma célula marcada com '{IMAGE_PATH_TAG}' "
            f"em {NOTEBOOK_PATH.name}; encontrei {len(image_path_cells)}."
        )
    return cells, image_path_cells[0]


def save_figures_in(output_dir):
    figure_number = 0

    def save_all_figures(*_args, **_kwargs):
        nonlocal figure_number
        for number in plt.get_fignums():
            figure_number += 1
            figure = plt.figure(number)
            figure.savefig(
                output_dir / f"grafico_{figure_number:02d}.png",
                dpi=150,
                bbox_inches="tight",
            )
            plt.close(figure)

    plt.show = save_all_figures


def image_files():
    if not DATASET_DIR.is_dir():
        raise FileNotFoundError(f"Pasta de imagens não encontrada: {DATASET_DIR}")

    images = sorted(
        (
            path
            for path in DATASET_DIR.iterdir()
            if path.is_file() and path.suffix.lower() in IMAGE_EXTENSIONS
        ),
        key=lambda path: path.name.casefold(),
    )
    if not images:
        raise FileNotFoundError(
            f"Nenhuma imagem compatível encontrada em {DATASET_DIR}."
        )
    return images


def process_image(image_path, cells, image_path_cell):
    output_dir = RESULTS_DIR / image_path.stem
    output_dir.mkdir(parents=True, exist_ok=True)
    original_directory = Path.cwd()

    namespace = {
        "__name__": "__main__",
        "display": display_result,
        "nome_arquivo": str(image_path.resolve()),
    }

    try:
        os.chdir(output_dir)
        save_figures_in(output_dir)
        for index, cell in enumerate(cells, start=1):
            if cell is image_path_cell or cell.get("cell_type") != "code":
                continue
            source = "".join(cell.get("source", []))
            if source.strip():
                exec(compile(source, f"{NOTEBOOK_PATH.name}:cell-{index}", "exec"), namespace)
    finally:
        os.chdir(original_directory)

    return output_dir


def main():
    cells, image_path_cell = load_notebook_cells()
    images = image_files()
    print(f"Processando {len(images)} imagem(ns) de {DATASET_DIR}")

    for image_path in images:
        print(f"\n[{image_path.name}] Iniciando processamento...")
        output_dir = process_image(image_path, cells, image_path_cell)
        print(f"[{image_path.name}] Resultados salvos em: {output_dir}")

    print(f"\nProcessamento concluído. Resultados: {RESULTS_DIR}")


if __name__ == "__main__":
    main()
