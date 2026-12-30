# side('n01','B',True) = (face, cloth) of a fighter from another rig, mirrored when True (pictures are 1152 wide)
def side(e,s,flip=False):
    import copy
    g={};import numpy as np;g['np']=np;exec(open(f'rigs/{e}.py').read(),g);f=copy.deepcopy(g['F'][s]);c=g['CLOTH_'][s]
    if flip:
        m=lambda x:1151-x;f['foot']=(m(f['foot'][0]),f['foot'][1]);f['piv']=(m(f['piv'][0]),f['piv'][1]);f['mx']=[m(x) for x in f['mx']][::-1];f['my']=f['my'][::-1];f['c']=(m(f['c'][0]),f['c'][1]);f['face']=(m(f['face'][0]),)+tuple(f['face'][1:]);f['eyes']=[([m(x) for x in a][::-1],b[::-1],d[::-1]) for a,b,d in f['eyes']][::-1];f['brow']=[(m(x),y,r) for x,y,r in f['brow']][::-1];c=(m(c[1]),m(c[0]),c[2],c[3])
        if 'lidp' in f:f['lidp']=(m(f['lidp'][0]),f['lidp'][1])
    return f,c
