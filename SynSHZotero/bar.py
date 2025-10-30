from math import log10
from tqdm import tqdm

class tqdm_for_bytes(tqdm): 
    def __init__(self, *args, **kwargs): 
        kwargs["bar_format"] = '{l_bar}{bar}| {n_bytes}B/{total_bytes}B [{elapsed}<{remaining}, ' '{rate_bytes}B/s{postfix}]'
        super(tqdm_for_bytes, self).__init__(*args, **kwargs)
    @staticmethod
    def float2storage(size: float) -> str: 
        tlevel = int(log10(size))
        level = tlevel // 3
        level_pf = ['', 'k', 'M', 'G', 'T', 'P'][level]
        level_unit = 10. ** (level * 3)
        num = f"{size / level_unit:.3f} "[:-(tlevel - level * 3 + 1)]
        return f"{num}{level_pf}"
    
    @property
    def format_dict(self):
        d = super(tqdm_for_bytes, self).format_dict
        d.update(
            n_bytes = self.float2storage(d["n"]) if d["n"] else '?', 
            total_bytes = self.float2storage(d["total"]), 
            rate_bytes = self.float2storage(d["rate"]) if d["rate"] else '?', 
        )
        return d