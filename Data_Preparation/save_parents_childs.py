import json
from pathlib import Path

from Data_Preparation.prepare_Parents_Children import parents_children
from config import PARENTS_CHILDREN_PATH


# ****************** Saving Parents Children ******************

def save_parents_children(parents_children, parent_children_path):

    output_file = Path(parent_children_path)

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as f:

        json.dump(
            parents_children,
            f,
            ensure_ascii=False,
            indent=4
        )

    print(f"Successfully saved in {output_file}")


# ****************** Running Function ******************

save_parents_children(
    parents_children,
    PARENTS_CHILDREN_PATH
)










