from .base import Zotero
from typing import Iterable
import os


class LocalZotero(Zotero): 
    
    def listdir(self, path: str):
        return os.listdir(path)
    
    def listdir_with_size(self, path: str) -> dict[str, int]:
        return {f: os.path.getsize(os.path.join(path, f)) for f in os.listdir(path)}
    
    def get_attached_wrapper(self, tags: list[str]) -> Iterable[str]:
        return tags