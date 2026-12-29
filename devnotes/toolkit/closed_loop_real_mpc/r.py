import capnp,zstandard,sys
capnp.remove_import_hook()
log=capnp.load('/home/claude/sim/openpilot/cereal/log.capnp',imports=['/home/claude/sim/openpilot/cereal','/home/claude/sim/opendbc_repo/opendbc/car','/home/claude/code'])
d=zstandard.ZstdDecompressor().stream_reader(open('/home/claude/log/00000573--957ad55cb8--31/rlog.zst','rb')).read()
def msgs(): 
    return log.Event.read_multiple_bytes(d,traversal_limit_in_words=2**62)
def collect():
    t0=None; rows=[]; S={}
    for m in msgs():
        w=m.which()
        if t0 is None and w=='carState': t0=m.logMonoTime
        if w in('carState','radarState','longitudinalPlan','carControl','carrotMan','modelV2','selfdriveState','liveTracks'):
            S[w]=getattr(m,w)
        if w=='longitudinalPlan' and t0 and len(S)>=8:
            rows.append(((m.logMonoTime-t0)/1e9,dict(S)))
    return rows
