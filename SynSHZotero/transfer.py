from .bar import tqdm_for_bytes
from .lang import txtTRANSFER_BAR, txtTRANSFER_WARNING
from .remote import RemoteOS
from abc import ABC, abstractmethod



class RemoteTransfer(ABC): 
    def __init__(self, from_path: str, to_path: str, size: int, tag: str): 
        self.from_path = from_path
        self.to_path = to_path
        self.size = size
        self.tag = tag
    
    @abstractmethod
    def run(self, remote: RemoteOS): pass

class RemoteDownload(RemoteTransfer): 
    def run(self, remote: RemoteOS): 
        sftp_client = remote.client.open_sftp()
        sftp_client.get(self.from_path, self.to_path)
        sftp_client.close()

class RemoteUpload(RemoteTransfer): 
    def run(self, remote: RemoteOS): 
        sftp_client = remote.client.open_sftp()
        sftp_client.put(self.from_path, self.to_path)
        sftp_client.close()

class RemoteTransferBatch: 
    def __init__(self, tasks: list[RemoteTransfer]): 
        self.tasks = tasks
        self.size = sum([task.size for task in self.tasks])

    def run(self, remote: RemoteOS): 
        n = len(self.tasks)
        if not n: return
        bar = tqdm_for_bytes(
            total = self.size, 
            desc = txtTRANSFER_BAR
        )
        for i, task in enumerate(self.tasks): 
            bar.set_description(txtTRANSFER_BAR + f"({i}/{n}, {task.tag})")
            try: 
                task.run(remote)
            except: 
                print("\n" + txtTRANSFER_WARNING.format(tag = task.tag, path = task.from_path))
            finally: pass
            bar.update(task.size)
        bar.close()