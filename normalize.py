import ast,copy
from pathlib import Path
def normalize(path):
    tree=ast.parse(Path(path).read_text())
    global_imports=[x for x in tree.body if isinstance(x,(ast.Import,ast.ImportFrom))]
    out={}
    for fn0 in (x for x in tree.body if isinstance(x,ast.FunctionDef)):
        fn=copy.deepcopy(fn0)
        local_imports=[x for x in fn.body if isinstance(x,(ast.Import,ast.ImportFrom))]
        names={x.id for x in ast.walk(fn) if isinstance(x,ast.Name)}
        add=[x for x in global_imports if any((a.asname or a.name) in names for a in x.names)]
        fn.body=[copy.deepcopy(x) for x in add+local_imports]+[x for x in fn.body if not isinstance(x,(ast.Import,ast.ImportFrom))]
        if isinstance(fn.body[0],ast.Expr) and isinstance(fn.body[0].value,ast.Constant) and isinstance(fn.body[0].value.value,str): fn.body.pop(0)
        params={a.arg for a in fn.args.args}
        imported={a.asname or a.name for x in fn.body if isinstance(x,(ast.Import,ast.ImportFrom)) for a in x.names}
        local={x.id for x in ast.walk(fn) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store)}
        local|={a.arg for x in ast.walk(fn) if isinstance(x,ast.Lambda) for a in x.args.args}
        local-=params|imported
        mapping={}
        class Rename(ast.NodeTransformer):
            def new(self,name):
                if name not in local:return name
                if name not in mapping:mapping[name]='v'+str(len(mapping)+1)
                return mapping[name]
            def visit_Name(self,x):
                x.id=self.new(x.id);return x
            def visit_arg(self,x):
                x.arg=self.new(x.arg);return x
        Rename().visit(fn)
        ast.fix_missing_locations(fn)
        out[fn.name]=ast.unparse(fn)
    return out
g=normalize('gpt.py');c=normalize('claude.py')
for fname,src in [('gpt_norm.py',g),('claude_norm.py',c)]:
    Path(fname).write_text('\n\n\n'.join(src.values())+'\n')
print('Identical pairs:',[i for i,n in enumerate(g,1) if g[n]==c[n]])
