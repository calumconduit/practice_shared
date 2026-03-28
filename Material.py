import tomllib
from pathlib import Path
from dataclasses import dataclass

@dataclass(frozen=True)
class Material:
    name: str
    density: int
    modulus: int

    def __post_init__(self):
        print(f"--- {self.name.upper()} Created ---")
        print(f"Density: {self.density} | Modulus: {self.modulus}\n")

class LibraryMeta(type):
    """Metaclass to allow brackets [] directly on the MaterialLibrary class."""
    _PATH = Path("materials.toml")
    _DATA = tomllib.loads(_PATH.read_text()) if _PATH.exists() else {}

    def __call__(cls, name: str) -> Material:
        name = name.lower()
        if name not in cls._DATA:
            raise KeyError(f"Material '{name}' not found in {cls._PATH}")
        
        return Material(name=name, **cls._DATA[name])

class MaterialLibrary(metaclass=LibraryMeta):
    """The interface class. No initialization needed."""
    pass

""" # --- Usage ---
# No 'library = MaterialLibrary()'
# No '.get()'
steel = MaterialLibrary["steel"]
alum = MaterialLibrary["aluminium"]
 """