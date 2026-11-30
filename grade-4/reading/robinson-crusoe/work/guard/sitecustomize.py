"""Keep shared builders from writing outside rc1-owned repository paths."""
import builtins, io, os
from pathlib import Path
_ROOT=Path('/private/tmp/codex-lanes/rc16-rc1').resolve()
_U=_ROOT/'grade-4/reading/robinson-crusoe'
_OPEN=builtins.open

def _owned(p):
    if p == _ROOT/'index.html' or p in [_U/x for x in ('unit.json','README.md','index.html')]: return True
    try: first=p.relative_to(_U).parts[0]
    except (ValueError,IndexError): return False
    return first=='work' or any(first.startswith(f'ch{n:02d}-') for n in range(1,7))
class _IdenticalWrite(io.StringIO):
    def __init__(self,path,encoding):
        super().__init__(); self.path=path; self.encoding_name=encoding or 'utf-8'
    def close(self):
        if not self.closed:
            data=self.getvalue().encode(self.encoding_name)
            if not self.path.exists() or self.path.read_bytes()!=data:
                raise PermissionError(f'rc1 ownership guard: builder would change {self.path}')
        super().close()
def guarded_open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None):
    if isinstance(file,(str,bytes,os.PathLike)) and any(x in mode for x in 'wax+'):
        p=Path(os.fsdecode(file)).resolve()
        if p.is_relative_to(_ROOT) and not _owned(p):
            if mode=='w': return _IdenticalWrite(p,encoding)
            raise PermissionError(f'rc1 ownership guard: write to {p}')
    return _OPEN(file,mode,buffering,encoding,errors,newline,closefd,opener)
builtins.open=guarded_open
# ready.py rolls every saved index back even on a stage failure. Skip identical
# protected copies before shutil can touch either content or file metadata.
import shutil
_COPY2=shutil.copy2
def guarded_copy2(src,dst,*,follow_symlinks=True):
    p=Path(dst).resolve()
    if p.is_relative_to(_ROOT) and not _owned(p):
        if p.is_file() and Path(src).read_bytes()==p.read_bytes(): return dst
        raise PermissionError(f'rc1 ownership guard: copy would change {p}')
    return _COPY2(src,dst,follow_symlinks=follow_symlinks)
shutil.copy2=guarded_copy2
