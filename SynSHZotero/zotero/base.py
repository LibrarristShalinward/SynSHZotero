from ..lang import txtZOTERO_TAG_ERROR
from abc import ABC, abstractmethod
from functools import cached_property
from typing import Iterable



class Zotero(ABC): 
    def __init__(self, home: str, attatched_ext: tuple[str] = (".pdf", ), check_unequal_size_file: bool = False) -> None:
        self.home = home
        self.attatched_ext = attatched_ext
        self.cusf = check_unequal_size_file

    @abstractmethod
    def listdir(self, path: str) -> list[str]: ...

    @abstractmethod
    def listdir_with_size(self, path: str) -> dict[str, int]: ...

    @abstractmethod
    def get_attached_wrapper(self, tags: list[str]) -> Iterable[str]: ...

    def is_zotero_tag(self, tag: str) -> bool: 
        if not len(tag) == 8: return False
        for c in tag: 
            if '0' <= c <= '9': continue
            if 'A' <= c <= 'Z': continue
            return False
        return True

    @cached_property
    def items(self) -> list[str]:
        return [f for f in self.listdir(self.home) if self.is_zotero_tag(f)]
    
    @cached_property
    def attatched(self) -> dict[str, dict[str, int]]:
        return {
            tag: {
                    f: s
                    for f, s in self.listdir_with_size(
                        f"{self.home}\\{tag}"
                    ).items()
                if f.endswith(self.attatched_ext)
            }
            for tag in self.get_attached_wrapper(self.items)
        }
    
    def __getitem__(self, tag: str | tuple[str, str]) -> str: 
        if isinstance(tag, str): 
            return f"{self.home}\\{tag}"
        elif isinstance(tag, tuple): 
            local_path = "\\".join(tag)
            return f"{self.home}\\{local_path}"
        else: 
            raise TypeError(txtZOTERO_TAG_ERROR)
    
    def __sub__(self, other: Zotero): 
        diff: list[tuple[str, str, int]] = []
        for tag in set(self.items) - set(other.items): 
            for f, s in self.attatched[tag].items(): 
                diff.append((tag, f, s))
        for tag in set(self.items) & set(other.items): 
            for f in set(self.attatched[tag].keys()) - set(other.attatched[tag].keys()): 
                diff.append((tag, f, self.attatched[tag][f]))
            if self.cusf: 
                for f in set(self.attatched[tag].keys()) & set(other.attatched[tag].keys()): 
                    if self.attatched[tag][f] != other.attatched[tag][f]: 
                        diff.append((tag, f, self.attatched[tag][f]))
        return diff