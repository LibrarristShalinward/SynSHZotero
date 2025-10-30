from SynSHZotero import LocalZotero, RemoteOS, RemoteZotero, ZoteroSychor
from pathlib import Path
import json

with open(
            Path(__file__).parent / "config.json", "r"
        ) as f: 
    config = json.load(f)

if __name__ == "__main__": 
    sych = ZoteroSychor(
        LocalZotero(config["local_path"]), 
        RemoteZotero(
            config["remote_path"], 
            RemoteOS(
                hostname = config["hostname"], 
                username = config["username"], 
                password = config["passward"], 
                encoding = config["encoding"]
            )
        )
    )
    sych.pull()
    sych.push()