"""Explicit module allow-list; never executes arbitrary filenames."""
from dataclasses import dataclass
@dataclass(frozen=True)
class AnalysisModule:
    method_id: str
    module_id: str
    input_schema: dict
    required_conditions: tuple
    output_schema: dict
    dependencies: tuple
    run: object
class AnalysisRunner:
    def __init__(self): self.modules={}
    def register(self,module):
        if module.module_id in self.modules: raise ValueError('Duplicate module')
        self.modules[module.module_id]=module
    def run(self,module_id,data,context,parameters):
        if module_id not in self.modules: raise ValueError('Unregistered module')
        return self.modules[module_id].run(data=data,context=context,parameters=parameters)
