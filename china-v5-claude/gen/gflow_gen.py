"""Google Flow backend (via gflow-cli) with the same CLI as gen/ark.py.
  python3 gen/gflow_gen.py image <jobs.json> <out_dir> name [name ...]
  python3 gen/gflow_gen.py video <jobs.json> <out_dir> name [name ...]
  python3 gen/gflow_gen.py codex <out.png> <prompt>        # drop-in for CODEX_IMG (plates/gen.sh)
Seedream / GPT Image -> Nano Banana (GFLOW_IMG_MODEL, default nano-pro); images use Flow's daily image quota, no credits.
Seedance -> Veo / Omni (GFLOW_VID_MODEL, default veo-lite), 720p; costs Flow credits. GFLOW_MAX_CREDITS caps each clip.
Outputs are resized (Lanczos) to the size the original pipeline expects so lock.py / framing work unchanged.
Names are required (never runs a whole json). Runs sequentially: gflow drives one browser."""
import json, os, subprocess, sys, shutil, tempfile
from pathlib import Path
from PIL import Image

IMG_MODEL = os.environ.get('GFLOW_IMG_MODEL', 'nano2')  # nano-pro 16:9 hit a UI-selector failure (exit 23) on gflow 0.115
VID_MODEL = os.environ.get('GFLOW_VID_MODEL', 'veo-lite')
MAX_CREDITS = os.environ.get('GFLOW_MAX_CREDITS')
# GPT-Image plate sizes in the original project (lock.json); default 1664x936.
PLATE_SIZE = {'robe2': (1344, 756), 'celadon2': (1672, 941), 'horse': (1584, 891), 'qinghua_dish': (1254, 1254)}


def gflow(args):
    print('  $ gflow ' + ' '.join(a if len(a) < 60 else a[:57] + '...' for a in args), flush=True)
    r = subprocess.run(['gflow'] + args, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f'exit {r.returncode}: {(r.stderr or r.stdout)[-600:]}')
    return r.stdout


def gen_image(prompt, dst, size, ref=None):
    dst = Path(dst)
    w, h = size
    aspect = '1:1' if w == h else '16:9'
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / 'out.png'
        args = ['image', 'i2i' if ref else 't2i', '--model', IMG_MODEL, '--aspect', aspect, '-n', '1',
                '--out-file', str(tmp), '--json']
        if ref:
            args += ['--ref', str(Path(ref).resolve())]
        args.append(prompt)
        out = gflow(args)
        try:
            src = Path(json.loads(out[out.index('{'):])['images'][0]['local_path'])
        except Exception:
            src = next((p for p in Path(td).iterdir() if p.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp')), None)
        if not src or not src.exists():
            raise RuntimeError('gflow returned no image file: ' + out[-400:])
        im = Image.open(src).convert('RGB')
        raw = im.size
        if im.size != (w, h):
            im = im.resize((w, h), Image.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst)
    return raw, out


def image(name, job, out):
    dst = out / f'{name}.png'
    if dst.exists():
        return f'skip {name}'
    w, h = map(int, job.get('size', '2560x1440').split('x'))
    raw, res = gen_image(job['prompt'], dst, (w, h), job.get('image'))
    (out / f'{name}.json').write_text(json.dumps(dict(job, backend='gflow', model=IMG_MODEL, raw_size=raw, size_out=f'{w}x{h}'),
                                                ensure_ascii=False, indent=1))
    return f'OK {name} {raw[0]}x{raw[1]} -> {w}x{h}'


def video(name, job, out):
    dst = out / f'{name}.mp4'
    if dst.exists():
        return f'skip {name}'
    dur = int(job.get('duration', 4))
    model = job.get('gflow_model', VID_MODEL)
    if model.startswith('veo'):
        dur = 4 if dur <= 4 else 6 if dur <= 6 else 8
    args = ['video', 'i2v', '--initial-frame', str(Path(job['image']).resolve()), '--aspect', '16:9',
            '--model', model, '--duration', str(dur), '--resolution', '720p', '--out-file', str(dst.resolve()), '--json']
    if job.get('last'):
        args += ['--end-frame', str(Path(job['last']).resolve())]
    if MAX_CREDITS:
        args += ['--max-credits', MAX_CREDITS]
    args.append(job['prompt'])
    res = gflow(args)
    (out / f'{name}.json').write_text(json.dumps(dict(job, backend='gflow', gflow_model=model, gflow_duration=dur, result=res[-2000:]),
                                                ensure_ascii=False, indent=1))
    return f'OK {name} {model} {dur}s'


def codex(dst, prompt):
    dst = Path(dst)
    size = PLATE_SIZE.get(dst.stem, (1664, 936))
    raw, _ = gen_image(prompt, dst, size)
    print(f'OK {dst.name} {raw[0]}x{raw[1]} -> {size[0]}x{size[1]}')


if __name__ == '__main__':
    kind = sys.argv[1]
    if kind == 'codex':
        codex(sys.argv[2], sys.argv[3]); sys.exit()
    jobs, out = json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3])
    names = sys.argv[4:]
    if not names:
        sys.exit('give job names explicitly (AGENTS.md rule 2)')
    out.mkdir(parents=True, exist_ok=True)
    fn = image if kind == 'image' else video
    fails = 0
    for n in names:
        try:
            print(fn(n, jobs[n], out), flush=True)
        except Exception as e:
            fails += 1
            print(f'FAIL {n} {e}', flush=True)
    sys.exit(1 if fails else 0)
