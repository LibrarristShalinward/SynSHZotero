from .zotero import LocalZotero, RemoteZotero
from .transfer import RemoteTransferBatch, RemoteDownload, RemoteUpload
import os



class ZoteroSychor: 
    def __init__(self, 
                local_zotero: LocalZotero, 
                remote_zotero: RemoteZotero, 
            ): 
        self.local, self.remote = local_zotero, remote_zotero
    
    def pull(self): 
        for tag in set(self.remote.items) - set(self.local.items): 
            print(f"mkdir {self.local[tag]}")
            os.makedirs(self.local[tag])
        
        RemoteTransferBatch(
            [
                RemoteDownload(
                    self.remote[tag, fn], 
                    self.local[tag, fn], 
                    size, 
                    tag
                )
                for tag, fn, size in sorted(self.remote - self.local)
            ]
        ).run(self.remote.remote)
    
    def push(self): 
        for tag in set(self.local.items) - set(self.remote.items): 
            self.remote.remote(f"mkdir {self.remote[tag]}")
        
        RemoteTransferBatch(
            [
                RemoteUpload(
                    self.local[tag, fn], 
                    self.remote[tag, fn], 
                    size, 
                    tag
                )
                for tag, fn, size in sorted(self.local - self.remote)
            ]
        ).run(self.remote.remote)