import pandas as pd
from pathlib import Path
import json

txts = pd.read_csv(
    Path(__file__).parent / "texts.csv"
)
with open(
            Path(__file__).parent.parent.parent / "config.json", "r"
        ) as f: 
    txt_line = txts[txts["lang"] == json.load(f)["LANG"]]

txtZOTERO_TAG_ERROR = txt_line["zotero_tag_error"].values[0]
txtREMOTE_ZOTERO_BAR = txt_line["remote_zotero_bar"].values[0]
txtTRANSFER_BAR = txt_line["transfer_bar"].values[0]
txtTRANSFER_WARNING = txt_line["transfer_warning"].values[0]