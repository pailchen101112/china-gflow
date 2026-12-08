"""Google Flow backend via ego-browser (zero Chrome popup windows).
Reuses one signed-in tab inside ego-browser TaskSpace to mint Enterprise reCAPTCHA tokens and call
Flow's batchexecute RPCs directly (jHPbke, ogiZ0b, maseQ, eb1hJf, jwpduf, as29s, nzlxg).

CLI matches gen/ark.py and CODEX_IMG:
  python3 gen/ego_flow.py image <jobs.json> <out_dir> name [name ...]
  python3 gen/ego_flow.py video <jobs.json> <out_dir> name [name ...]
  python3 gen/ego_flow.py codex <out.png> <prompt>
  python3 gen/ego_flow.py credits
"""
import base64, json, os, secrets, subprocess, sys, tempfile, time, urllib.parse, urllib.request, uuid
from pathlib import Path
from PIL import Image

SPACE_ID = int(os.environ.get('EGO_SPACE_ID', '1'))
PROJECT_CACHE = Path(__file__).resolve().parent.parent / '.flow_project_id'
PROJECT_ID = os.environ.get('FLOW_PROJECT_ID', '') or (PROJECT_CACHE.read_text().strip() if PROJECT_CACHE.exists() else '')
IMG_WIRE_MODEL = os.environ.get('FLOW_IMG_MODEL', 'BELUGA')  # BELUGA = Nano Banana 2.1, GEM_PIX_2 = Nano Banana Pro
# Default video wire key: 'macaron_cookie' -> Omni 1.2 Flash 720p (macaron_cookie_i2v_{dur}s), or 'veo_3_1_i2v_lite'
VID_WIRE_KEY = os.environ.get('FLOW_VID_KEY', 'macaron_cookie')
PLATE_SIZE = {'robe2': (1344, 756), 'celadon2': (1672, 941), 'horse': (1584, 891), 'qinghua_dish': (1254, 1254)}
UUID_LEN = 36


def is_uuid(v):
    if not isinstance(v, str) or len(v) != UUID_LEN:
        return False
    try:
        uuid.UUID(v)
        return True
    except ValueError:
        return False


def parse_frames(text):
    body = text.lstrip()
    if body.startswith(")]}'"):
        body = body[4:]
    dec = json.JSONDecoder()
    frames, errors = [], []
    for raw in body.splitlines():
        line = raw.strip()
        if not line.startswith('['):
            continue
        try:
            decoded, _ = dec.raw_decode(line)
        except ValueError:
            continue
        if not isinstance(decoded, list):
            continue
        for item in decoded:
            if isinstance(item, list) and len(item) >= 3 and item[0] == 'wrb.fr' and isinstance(item[1], str):
                if isinstance(item[2], str):
                    try:
                        frames.append((item[1], json.loads(item[2])))
                    except ValueError:
                        frames.append((item[1], None))
                elif item[2] is None and len(item) > 5:
                    errors.append((item[1], item[5]))
    return frames, errors


def walk_lists(node):
    if not isinstance(node, list):
        return []
    out = [node]
    for c in node:
        out.extend(walk_lists(c))
    return out


def parse_image_url(text):
    frames, errors = parse_frames(text)
    if errors and not frames:
        raise RuntimeError(f'RPC error: {errors}')
    for rid, payload in frames:
        if rid != 'ogiZ0b':
            continue
        for node in walk_lists(payload):
            if len(node) >= 7 and is_uuid(node[0]) and is_uuid(node[2]) and isinstance(node[6], list):
                c = node[6]
                details = c[0] if len(c) > 0 and isinstance(c[0], list) else None
                dims = c[2] if len(c) > 2 and isinstance(c[2], list) else None
                if details and dims and len(details) > 13 and len(dims) >= 2:
                    u = details[13]
                    if isinstance(u, str) and u.startswith('https://'):
                        return dict(media_id=node[0], workflow_id=node[2], url=u, dims=(dims[0], dims[1]), seed=details[1])
    raise RuntimeError(f'No ogiZ0b image record in reply ({len(text)} chars): {text[:300]}')


def parse_first_uuid(text):
    frames, errors = parse_frames(text)
    if errors and not frames:
        raise RuntimeError(f'Upload RPC error: {errors}')
    for _, payload in frames:
        for node in walk_lists(payload):
            for x in node:
                if is_uuid(x):
                    return x
    raise RuntimeError(f'No UUID in upload reply: {text[:300]}')


def find_video_record(payload, wf_id=None):
    for node in walk_lists(payload):
        if len(node) >= 6 and is_uuid(node[0]) and is_uuid(node[1]) and is_uuid(node[2]) and isinstance(node[5], list):
            if wf_id is None or node[0] == wf_id:
                sc = node[5][8] if len(node[5]) > 8 and isinstance(node[5][8], list) else None
                st = sc[0] if sc else None
                err = sc[1] if sc and len(sc) > 1 else None
                sz = node[5][13] if len(node[5]) > 13 else None
                return dict(workflow_id=node[0], project_id=node[1], media_id=node[2], status=st, error=err, size=sz, raw=node)
    return None


def find_original_video_url(text, wf_id):
    frames, _ = parse_frames(text)
    for rid, payload in frames:
        if rid != 'as29s':
            continue
        for node in walk_lists(payload):
            if len(node) >= 6 and node[0] == wf_id:
                for sub in walk_lists(node):
                    for v in sub:
                        if isinstance(v, str) and v.startswith('https://') and f'/video/{wf_id}' in v:
                            return v
    return None


def ego_rpc(rpcid, action, payload_fn_body):
    """Run inside ego-browser: ensure project page loaded, mint token if action is set, POST batchexecute."""
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as tf:
        out_path = tf.name
    js = f"""
const fs = await import("node:fs/promises");
const SPACE_ID = {SPACE_ID};
let PROJECT_ID = {json.dumps(PROJECT_ID)};
const entries = await listTaskSpaces();
const entry = entries.find((s) => s.id === SPACE_ID);
const task = !entry
  ? await taskSpace("Google Flow china replication")
  : entry.ownership === "user"
    ? await claimTaskSpace(SPACE_ID)
    : entry.ownership === "agentDelegatedToUser"
      ? await takeOverTaskSpace(SPACE_ID)
      : await taskSpace(SPACE_ID);
let pages = await task.pages();
const page = pages[0] ?? (await task.adopt((await task.tabs())[0].page));
if (!PROJECT_ID) {{
  await page.goto("https://flow.google.com/", {{ timeout: 45000 }});
  await page.waitForLoadState();
  await page.waitForTimeout(2500);
  const wiz0 = await page.evaluate(() => ({{ at: window.WIZ_global_data?.SNlM0e, fsid: window.WIZ_global_data?.FdrFJe, bl: window.WIZ_global_data?.cfb2h }}));
  const cq = new URLSearchParams({{ rpcids: "jHPbke", "source-path": "/", bl: wiz0.bl, "f.sid": wiz0.fsid, hl: "en", _reqid: "13001", rt: "c" }});
  const cb = new URLSearchParams({{ "f.req": JSON.stringify([[["jHPbke", JSON.stringify(["projects/*", [null, ["china-r1"]], [null, 22]]), null, "generic"]]]), at: wiz0.at }}).toString();
  const cr = await page.fetch("/_/AiSandboxAngularFrontend/data/batchexecute?" + cq.toString(), {{
    method: "POST", headers: {{ "content-type": "application/x-www-form-urlencoded;charset=UTF-8", "x-same-domain": "1" }}, body: cb,
  }});
  const m = cr.body.match(/[0-9a-f]{{8}}-[0-9a-f]{{4}}-[0-9a-f]{{4}}-[0-9a-f]{{4}}-[0-9a-f]{{12}}/i);
  if (!m) throw new Error("Failed to auto-create Flow project via jHPbke");
  PROJECT_ID = m[0];
  await fs.writeFile({json.dumps(str(PROJECT_CACHE))}, PROJECT_ID + "\\n");
}}
const cur = await page.url();
if (!cur.startsWith("https://flow.google.com/project/")) {{
  await page.goto("https://flow.google.com/project/" + PROJECT_ID, {{ timeout: 45000 }});
  await page.waitForLoadState();
  await page.waitForTimeout(3000);
}}
const info = await page.evaluate(async (act) => {{
  let token = null;
  if (act) {{
    let siteKey = null;
    for (let i = 0; i < 16; i++) {{
      const s = [...document.querySelectorAll('script[src*="recaptcha/enterprise.js"]')][0];
      siteKey = (s?.getAttribute('src') || '').match(/[?&]render=([^&]+)/)?.[1];
      if (siteKey && typeof grecaptcha !== 'undefined' && grecaptcha.enterprise) break;
      await new Promise(r => setTimeout(r, 500));
    }}
    if (!siteKey) throw new Error("No reCAPTCHA siteKey on " + location.href);
    token = await new Promise((resolve, reject) => {{
      grecaptcha.enterprise.ready(() => {{
        grecaptcha.enterprise.execute(siteKey, {{ action: act }}).then(resolve).catch(reject);
      }});
    }});
  }}
  const wiz = window.WIZ_global_data || {{}};
  return {{ token, at: wiz.SNlM0e, fsid: wiz.FdrFJe, bl: wiz.cfb2h }};
}}, {json.dumps(action)});
{payload_fn_body}
const q = new URLSearchParams({{
  rpcids: {json.dumps(rpcid)},
  "source-path": "/project/" + PROJECT_ID,
  bl: info.bl,
  "f.sid": info.fsid,
  hl: "en",
  _reqid: String(10000 + Math.floor(Math.random() * 89999)),
  rt: "c",
}});
const body = new URLSearchParams({{
  "f.req": JSON.stringify([[[{json.dumps(rpcid)}, JSON.stringify(payload), null, "generic"]]]),
  at: info.at,
}}).toString();
const res = await page.fetch("/_/AiSandboxAngularFrontend/data/batchexecute?" + q.toString(), {{
  method: "POST",
  headers: {{
    "content-type": "application/x-www-form-urlencoded;charset=UTF-8",
    "x-same-domain": "1",
  }},
  body,
  timeout: 120000,
}});
await fs.writeFile({json.dumps(out_path)}, JSON.stringify({{ status: res.status, body: res.body }}));
console.log({{ spaceId: task.spaceId, status: res.status, bytes: res.body.length }});
"""
    r = subprocess.run(['ego-browser', 'nodejs'], input=js, capture_output=True, text=True)
    if r.returncode != 0:
        Path('/tmp/last_ego_fail.mjs').write_text(js)
        Path(out_path).unlink(missing_ok=True)
        raise RuntimeError(f'ego-browser exit {r.returncode}: {(r.stderr or r.stdout)[-600:]}')
    data = json.loads(Path(out_path).read_text())
    Path(out_path).unlink(missing_ok=True)
    if data['status'] != 200:
        raise RuntimeError(f'HTTP {data["status"]}: {data["body"][:300]}')
    return data['body']


def download_url(url, dst):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = r.read()
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    Path(dst).write_bytes(data)
    return len(data)


def upload_image(local_path):
    p = Path(local_path)
    raw = p.read_bytes()
    mime = 'image/png' if raw[:8] == b'\x89PNG\r\n\x1a\n' else 'image/jpeg'
    disp = f'{p.stem}-{secrets.token_hex(4)}{p.suffix}'
    b64 = base64.b64encode(raw).decode('ascii')
    ids = [str(uuid.uuid4()).upper(), str(uuid.uuid4()).upper()]
    with tempfile.NamedTemporaryFile('w', suffix='.b64', delete=False) as bf:
        bf.write(b64)
        b64_file = bf.name
    try:
        js_payload = f"""
const b64 = await fs.readFile({json.dumps(b64_file)}, "utf8");
const ctx = [null, 22, null, null, null, PROJECT_ID, null, null, null, null, [info.token, 1]];
const payload = [ctx, b64, {json.dumps(mime)}, 1, null, null, null, null, {json.dumps(disp)}, null, {json.dumps(ids[0])}, {json.dumps(ids[1])}];
"""
        reply = ego_rpc('maseQ', 'UPLOAD_IMAGE', js_payload)
    finally:
        Path(b64_file).unlink(missing_ok=True)
    media_id = parse_first_uuid(reply)
    return media_id, disp


def centred_crop(width, height, aspect_slot=2):
    target = 9 / 16 if aspect_slot == 1 else 16 / 9
    source = width / height
    if source > target:
        f = target / source
        box = [0.0, (1 - f) / 2, 1.0, (1 + f) / 2]
    else:
        f = source / target
        box = [(1 - f) / 2, 0.0, (1 + f) / 2, 1.0]
    rounded = [round(v, 6) for v in box]
    return [None if v == 0 else (1 if v == 1 else v) for v in rounded]


def gen_image(prompt, dst, size, ref=None):
    dst = Path(dst)
    w, h = size
    aspect_wire = 1 if w == h else 3  # 1 = 1:1, 3 = 16:9
    references = []
    if ref:
        mid, disp = upload_image(ref)
        references.append((mid, disp))
    seed = 1 + secrets.randbelow(2**31 - 1)
    batch_id = str(uuid.uuid4()).upper()
    if references:
        media_slot = [[mid, None, None, None, 1] for mid, _ in references]
        doc = [[[None, [[mid, disp] for mid, disp in references]], [f'  {prompt}']]]
    else:
        media_slot = None
        doc = [[[prompt]]]
    js_payload = f"""
const ctx = [null, 22, null, null, null, PROJECT_ID, null, null, null, null, [info.token, 1]];
const imgEntry = [null, null, {json.dumps(media_slot)}, {seed}, {aspect_wire}, {json.dumps(IMG_WIRE_MODEL)}, null, [...ctx], {json.dumps(doc)}, null, null, null];
const payload = [null, [imgEntry], 1, ctx, [{json.dumps(batch_id)}]];
"""
    reply = ego_rpc('ogiZ0b', 'IMAGE_GENERATION', js_payload)
    rec = parse_image_url(reply)
    with tempfile.NamedTemporaryFile(suffix='.img', delete=False) as tf:
        tmp = tf.name
    try:
        download_url(rec['url'], tmp)
        im = Image.open(tmp).convert('RGB')
        raw_size = im.size
        if raw_size != (w, h):
            im = im.resize((w, h), Image.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst)
    finally:
        Path(tmp).unlink(missing_ok=True)
    return raw_size, rec


def run_image_job(name, job, out):
    dst = out / f'{name}.png'
    if dst.exists():
        return f'skip {name}'
    w, h = map(int, job.get('size', '2560x1440').split('x'))
    t0 = time.time()
    raw_size, rec = gen_image(job['prompt'], dst, (w, h), job.get('image'))
    meta = dict(job, backend='ego-flow', wire_model=IMG_WIRE_MODEL, media_id=rec['media_id'],
                workflow_id=rec['workflow_id'], seed=rec['seed'], raw_size=raw_size,
                size_out=f'{w}x{h}', seconds=round(time.time() - t0, 1))
    (out / f'{name}.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    return f'OK {name} {raw_size[0]}x{raw_size[1]} -> {w}x{h} ({meta["seconds"]}s)'


def run_video_job(name, job, out):
    dst = out / f'{name}.mp4'
    if dst.exists():
        return f'skip {name}'
    t0 = time.time()
    img_path = Path(job['image'])
    im = Image.open(img_path)
    w, h = im.size
    mid, disp = upload_image(img_path)
    crop = centred_crop(w, h, aspect_slot=2)
    dur = int(job.get('duration', 4))
    wire_key = job.get('flow_wire_key') or (f'macaron_cookie_i2v_{dur}s' if VID_WIRE_KEY == 'macaron_cookie' else VID_WIRE_KEY)
    ids = [str(uuid.uuid4()).upper(), str(uuid.uuid4()).upper()]
    batch_id = str(uuid.uuid4()).upper()
    start_slot = [None, mid, None, None, None, crop]
    item = [[None, None, [[[job['prompt']]]]], wire_key, 2, None, start_slot, [None, None, None, None, ids[0], ids[1]]]
    js_payload = f"""
const ctx = [null, 22, null, null, null, PROJECT_ID, null, null, null, null, [info.token, 1]];
const item = {json.dumps(item)};
const payload = [[item], ctx, [{json.dumps(batch_id)}, 1]];
"""
    reply = ego_rpc('eb1hJf', 'VIDEO_GENERATION', js_payload)
    frames, errors = parse_frames(reply)
    if errors and not frames:
        raise RuntimeError(f'Video submit refused: {errors}')
    sub = None
    for rid, p in frames:
        if rid == 'eb1hJf':
            sub = find_video_record(p)
            if sub:
                break
    if not sub:
        raise RuntimeError(f'No record in eb1hJf reply: {reply[:300]}')
    wf_id = sub['workflow_id']
    print(f'  submitted {name}: workflow={wf_id} media={sub["media_id"]} key={wire_key}', flush=True)
    deadline = time.time() + 600
    while True:
        time.sleep(6)
        poll_reply = ego_rpc('jwpduf', None, f'const payload = [null, null, [[{json.dumps(wf_id)}]]];')
        pframes, perrs = parse_frames(poll_reply)
        rec = None
        for rid, p in pframes:
            if rid == 'jwpduf':
                rec = find_video_record(p, wf_id)
                if rec:
                    break
        if rec and rec['status'] == 3 and rec['media_id']:
            break
        if rec and rec['status'] not in (None, 2, 6, 4):
            raise RuntimeError(f'Flow video failed: status={rec["status"]} err={rec["error"]}')
        if rec and rec['status'] == 4 and rec['error']:
            raise RuntimeError(f'Flow video failed: {rec["error"]}')
        if time.time() > deadline:
            raise RuntimeError(f'Timeout polling {wf_id}')
    dl_reply = ego_rpc('as29s', None, f'const payload = [{json.dumps(wf_id)}];')
    vurl = find_original_video_url(dl_reply, wf_id)
    if not vurl:
        raise RuntimeError(f'No video URL in as29s reply for {wf_id}: {dl_reply[:300]}')
    nbytes = download_url(vurl, dst)
    meta = dict(job, backend='ego-flow', wire_key=wire_key, workflow_id=wf_id,
                media_id=sub['media_id'], start_media_id=mid, bytes=nbytes,
                seconds=round(time.time() - t0, 1))
    (out / f'{name}.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    return f'OK {name} {wire_key} {nbytes // 1024}KB ({meta["seconds"]}s)'


def read_credits():
    reply = ego_rpc('nzlxg', None, 'const payload = [];')
    frames, _ = parse_frames(reply)
    for rid, p in frames:
        if rid == 'nzlxg' and isinstance(p, list):
            print(f'Credits: {p[0]} (tier={p[2]})')
            return p[0]


if __name__ == '__main__':
    kind = sys.argv[1]
    if kind == 'credits':
        read_credits(); sys.exit(0)
    if kind == 'codex':
        dst, prompt = Path(sys.argv[2]), sys.argv[3]
        if dst.exists():
            print(f'skip {dst.name}'); sys.exit(0)
        size = PLATE_SIZE.get(dst.stem, (1664, 936))
        t0 = time.time()
        raw, _ = gen_image(prompt, dst, size)
        print(f'OK {dst.name} {raw[0]}x{raw[1]} -> {size[0]}x{size[1]} ({round(time.time()-t0,1)}s)')
        sys.exit(0)
    jobs, out = json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3])
    names = sys.argv[4:]
    if not names:
        sys.exit('give job names explicitly (AGENTS.md rule 2)')
    out.mkdir(parents=True, exist_ok=True)
    fn = run_image_job if kind == 'image' else run_video_job
    fails = 0
    for n in names:
        try:
            print(fn(n, jobs[n], out), flush=True)
        except Exception as e:
            fails += 1
            print(f'FAIL {n}: {e}', flush=True)
        time.sleep(1.0)
    sys.exit(1 if fails else 0)
