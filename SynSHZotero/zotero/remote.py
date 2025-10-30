from ..lang import txtREMOTE_ZOTERO_BAR
from ..remote import RemoteOS
from .base import Zotero
from tqdm import tqdm
from typing import Any, Generator



class RemoteZotero(Zotero): 
    def __init__(self, home: str, remote: RemoteOS, attatched_ext: tuple[str] = (".pdf", ), check_unequal_size_file: bool = False) -> None:
        Zotero.__init__(self, home, attatched_ext, check_unequal_size_file)
        self.remote = remote
    
    def listdir(self, path: str) -> list[str]:
        return self.remote.listdir(path)
    
    def listdir_with_size(self, path: str) -> dict[str, int]:
        return self.remote.listdir_with_size(path)
    
    def get_attached_wrapper(self, tags: list[str]) -> Generator[str, Any, None]: 
        bar = tqdm(tags, txtREMOTE_ZOTERO_BAR)
        def wrapper() -> Generator[str, Any, None]: 
            for tag in bar: 
                bar.set_description(txtREMOTE_ZOTERO_BAR + f"({tag})")
                yield tag
        return wrapper()