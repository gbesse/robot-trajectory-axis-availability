
import math

def run(data):
    axes, samples=data["axes"],data["samples"]
    if not isinstance(axes,list) or len(axes)>64 or not isinstance(samples,list) or len(samples)>10000:
        raise ValueError("samples")
    if any(not isinstance(a,str) or not a for a in axes) or len(set(axes))!=len(axes):
        raise ValueError("axes")
    available=[0]*len(axes)
    complete=0
    for row in samples:
        if not isinstance(row,list) or len(row)!=len(axes):
            raise ValueError("sample width")
        for i,value in enumerate(row):
            if value is not None:
                if type(value) not in (int,float) or not math.isfinite(value):
                    raise ValueError("measurement")
                available[i]+=1
        complete+=all(value is not None for value in row)
    return dict(complete_rows=complete,axes=[dict(axis=a,available=n,missing=len(samples)-n) for a,n in zip(axes,available)])
