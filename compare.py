"""From this directory run python compare.py /path/to/freefall > results.jsonl"""
import sys,pathlib,importlib.util,json,hashlib,time,wave,asyncio
def load(name):
    path=pathlib.Path(sys.argv[1])/'src/freefall/audio'/(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    sys.modules[name]=module
    spec.loader.exec_module(module)
    return module
async def run():
    local=load("local_speech")
    giga=load("gigaam").GigaAM()
    para=local.Model("parakeet:v3")
    pcm=bytes(24000)
    await giga.transcribe(pcm,24000)
    para.transcribe(pcm,24000)
    for i,line in enumerate(open("prompts.jsonl",encoding="utf8")):
        row=json.loads(line)
        path=pathlib.Path("wav",row['id']+".wav")
        with wave.open(str(path)) as f:
            assert (f.getframerate(),f.getsampwidth(),f.getnchannels())==(24000,2,1)
            pcm=f.readframes(f.getnframes())
        for backend in ["parakeet:v3","gigaam:v4"][::(-1 if i//2%2 else 1)]:
            out=dict(row,backend=backend,sha256=hashlib.sha256(pcm).hexdigest(),duration_ms=len(pcm)/48)
            t=time.perf_counter()
            try:
                text=para.transcribe(pcm,24000) if backend=="parakeet:v3" else await giga.transcribe(pcm,24000)
                out.update(text=text,error=None)
            except Exception as exc:
                out.update(text=None,error=type(exc).__name__)
            out["latency_ms"]=round((time.perf_counter()-t)*1000,2)
            print(json.dumps(out,ensure_ascii=False),flush=True)
asyncio.run(run())
