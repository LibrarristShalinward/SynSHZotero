from paramiko import AutoAddPolicy, SSHClient

class RemoteOS: 
    def __init__(self, 
                hostname: str,
                username: str,
                password: str,
                port: int = 22, 
                encoding: str = 'utf-8', 
                cmd_line_split: str = "\r\n", 
            ): 
        self.client = SSHClient()
        self.client.set_missing_host_key_policy(AutoAddPolicy())
        self.client.connect(hostname, port, username, password)
        self.encoding = encoding
        self.cmd_line_split = cmd_line_split
    
    def __call__(self, command: str) -> list[str]: 
        stdin, stdout, stderr = self.client.exec_command(command)
        out_str, err_str = stdout.read().decode(self.encoding), stderr.read().decode(self.encoding)
        if err_str: 
            raise OSError("\n".join(err_str.split(self.cmd_line_split)))
        else: 
            return out_str.split(self.cmd_line_split)
    
    def listdir(self, path: str) -> list[str]: 
        dir_out = self("dir " + path)
        return [i[36:] for i in dir_out[5:-3] if i[36:] not in [".", ".."]]
    
    def listdir_with_size(self, path: str) -> dict[str, int]: 
        dir_out = self("dir " + path)
        return {
            i[36:]: int(i[21:35].replace(",", ""))
            for i in dir_out[5:-3]
            if i[36:] not in [".", ".."]
        }