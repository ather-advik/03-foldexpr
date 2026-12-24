"""Safe constant folding for a restricted arithmetic AST."""
import ast, math
_ALLOWED=(ast.Add,ast.Sub,ast.Mult,ast.Div,ast.Pow)
def fold(expr,max_abs=1e100):
    tree=ast.parse(expr,mode='eval')
    def visit(n):
        if isinstance(n,ast.Expression): return visit(n.body)
        if isinstance(n,ast.Constant) and type(n.value) in (int,float): return n
        if isinstance(n,ast.Name): return n
        if isinstance(n,ast.BinOp) and type(n.op) in _ALLOWED:
            a,b=visit(n.left),visit(n.right)
            if isinstance(a,ast.Constant) and isinstance(b,ast.Constant):
                try: val=eval(compile(ast.fix_missing_locations(ast.Expression(ast.BinOp(a,n.op,b))), '<fold>','eval'),{'__builtins__':{}},{})
                except (ArithmeticError,OverflowError): return ast.BinOp(a,n.op,b)
                if isinstance(val,(int,float)) and math.isfinite(val) and abs(val)<=max_abs: return ast.copy_location(ast.Constant(val),n)
            return ast.copy_location(ast.BinOp(a,n.op,b),n)
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.UAdd,ast.USub)):
            v=visit(n.operand)
            if isinstance(v,ast.Constant): return ast.Constant(v.value if isinstance(n.op,ast.UAdd) else -v.value)
            return ast.UnaryOp(n.op,v)
        raise ValueError(f"unsupported expression node: {type(n).__name__}")
    result=ast.fix_missing_locations(ast.Expression(visit(tree)))
    return ast.unparse(result.body)

