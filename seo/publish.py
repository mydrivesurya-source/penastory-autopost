"""Pen A Story SEO publisher (runs in GitHub Actions, no laptop needed).

Reads what the daily Claude SEO task commits and pushes it live:

  seo/posts/YYYY-MM-DD-<slug>.md   new blog post -> penastory.com (WordPress REST API)
  seo/fixes/YYYY-MM-DD-<slug>.json title / meta fixes for an existing post or page
  seo/linkedin/YYYY-MM-DD.md        LinkedIn post (LinkedIn Posts API) - paused by Surya 26 Dec 2026
  seo/edits/YYYY-MM-DD-<slug>.json  exact-string swaps / appended CTA in a post body (see apply_edit)
  seo/quora/YYYY-MM-DD.md           Quora answer drafts (Quora has no API: never posted automatically)

Post file format (front matter between --- lines, then Markdown body):
  ---
  title: ...
  slug: ...
  meta_title: ...          (<= 60 chars)
  meta_description: ...    (<= 155 chars)
  focus_keyword: ...
  categories: Blog, Reading     (names; created if missing)
  tags: ebooks, reading habit
  status: publish          (publish | draft)
  ---
  Markdown body...

Fix file format (JSON):
  {"type": "posts"|"pages", "slug": "...", "meta_title": "...", "meta_description": "...",
   "focus_keyword": "...", "reason": "..."}

Secrets (repo Settings -> Secrets and variables -> Actions):
  WP_USER, WP_APP_PASSWORD   WordPress user + Application Password (Users -> Profile -> Application Passwords)
  LINKEDIN_TOKEN             LinkedIn access token with w_member_social (or w_organization_social)
  LINKEDIN_AUTHOR            urn:li:person:XXXX or urn:li:organization:XXXX
Variables (optional): WP_URL (default https://penastory.com), LINKEDIN_VERSION (default 202510)

Each item is done once: results go to seo/published.jsonl. Missing secrets never fail the run;
status/seo.json says what is waiting and why.
"""
import base64, datetime, glob, json, os, re, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "seo", "published.jsonl")
STATUS = os.path.join(ROOT, "status", "seo.json")
WP_URL = (os.environ.get("WP_URL") or "https://penastory.com").rstrip("/")
UA = "PenAStory-SEO-Bot/1.0 (+https://penastory.com)"


def now():
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).isoformat(timespec="seconds")


def done_keys():
    keys = set()
    if os.path.exists(LOG):
        for line in open(LOG, encoding="utf-8"):
            try:
                r = json.loads(line)
                if r.get("ok"):
                    keys.add(r["file"])
            except Exception:
                pass
    return keys


def log(rec):
    rec["at"] = now()
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps(rec, ensure_ascii=False))


def http(method, url, data=None, headers=None):
    h = {"User-Agent": UA, "Accept": "application/json"}
    h.update(headers or {})
    body = None
    if data is not None:
        body = json.dumps(data).encode()
        h["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode() or "{}"
            return r.status, (json.loads(raw) if raw.strip().startswith(("{", "[")) else raw), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:600], dict(e.headers or {})


# ---------------- WordPress ----------------
def wp_auth():
    u, p = os.environ.get("WP_USER"), os.environ.get("WP_APP_PASSWORD")
    if not (u and p):
        return None
    return {"Authorization": "Basic " + base64.b64encode(f"{u}:{p}".encode()).decode()}


def wp(method, path, data=None, auth=None):
    return http(method, f"{WP_URL}/wp-json/wp/v2/{path}", data, auth)


def parse_post(path):
    txt = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", txt, re.S)
    if not m:
        raise ValueError("missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta, m.group(2).strip()


def md_to_html(md):
    import markdown
    return markdown.markdown(md, extensions=["extra", "sane_lists"])


def term_ids(kind, names, auth):
    ids = []
    for n in [x.strip() for x in (names or "").split(",") if x.strip()]:
        st, res, _ = wp("GET", f"{kind}?search={urllib.parse.quote(n)}&per_page=20", auth=auth)
        hit = None
        if st == 200 and isinstance(res, list):
            hit = next((t for t in res if t.get("name", "").lower() == n.lower()), None)
        if not hit:
            st, hit, _ = wp("POST", kind, {"name": n}, auth)
            if st not in (200, 201):
                continue
        ids.append(hit["id"])
    return ids


def seo_meta(d):
    m = {}
    if d.get("meta_title"):
        m["rank_math_title"] = d["meta_title"]
    if d.get("meta_description"):
        m["rank_math_description"] = d["meta_description"]
    if d.get("focus_keyword"):
        m["rank_math_focus_keyword"] = d["focus_keyword"]
    return m


def rank_math(pid, d, auth):
    """Rank Math fields aren't writable via wp/v2 meta; use Rank Math's own endpoint."""
    m = seo_meta(d)
    if not m:
        return True
    st, _, _ = http("POST", f"{WP_URL}/wp-json/rankmath/v1/updateMeta",
                    {"objectID": pid, "objectType": "post", "meta": m}, auth)
    return st == 200


def publish_post(path, auth):
    meta, body = parse_post(path)
    slug = meta.get("slug") or re.sub(r"^\d{4}-\d\d-\d\d-", "", os.path.basename(path)[:-3])
    st, existing, _ = wp("GET", f"posts?slug={slug}&status=publish,draft,future", auth=auth)
    data = {
        "title": meta["title"],
        "slug": slug,
        "content": md_to_html(body),
        "status": meta.get("status", "publish"),
        "excerpt": meta.get("meta_description", ""),
        "categories": term_ids("categories", meta.get("categories"), auth),
        "tags": term_ids("tags", meta.get("tags"), auth),
        "meta": seo_meta(meta),
    }
    if st == 200 and isinstance(existing, list) and existing:
        pid = existing[0]["id"]
        st, res, _ = wp("POST", f"posts/{pid}", data, auth)
    else:
        st, res, _ = wp("POST", "posts", data, auth)
        if st == 400 and "meta" in str(res):        # SEO plugin meta not exposed to REST: retry without it
            data.pop("meta")
            st, res, _ = wp("POST", "posts", data, auth)
    ok = st in (200, 201)
    rm = rank_math(res["id"], meta, auth) if ok else False
    return {"ok": ok, "kind": "post", "url": res.get("link") if ok else None,
            "seo_meta_sent": rm, "error": None if ok else f"{st} {str(res)[:300]}"}


def apply_fix(path, auth):
    d = json.load(open(path, encoding="utf-8"))
    typ = d.get("type", "posts")
    st, res, _ = wp("GET", f"{typ}?slug={d['slug']}", auth=auth)
    if st != 200 or not res:
        return {"ok": False, "kind": "fix", "error": f"not found: {typ}/{d['slug']} ({st})"}
    pid, link = res[0]["id"], res[0].get("link")
    ok = rank_math(pid, d, auth)
    return {"ok": ok, "kind": "fix", "url": link if ok else None,
            "error": None if ok else "rankmath/v1/updateMeta failed"}


def apply_edit(path, auth):
    """seo/edits/*.json: {"type": "posts", "slug": ..., "replace": [{"old": ..., "new": ...}], "append": "<html>"}
    Exact-string swaps in the stored post body (every occurrence). Fails without writing if any 'old' is missing
    or the page is built with Elementor (its body isn't post_content)."""
    d = json.load(open(path, encoding="utf-8"))
    typ = d.get("type", "posts")
    st, res, _ = wp("GET", f"{typ}?slug={d['slug']}&context=edit&_fields=id,link,content,meta", auth=auth)
    if st != 200 or not res:
        return {"ok": False, "kind": "edit", "error": f"not found: {typ}/{d['slug']} ({st})"}
    item = res[0]
    if (item.get("meta") or {}).get("_elementor_edit_mode") == "builder":
        return {"ok": False, "kind": "edit", "error": "Elementor page: edit by hand"}
    raw = item["content"]["raw"]
    counts = []
    for r in d.get("replace", []):
        n = raw.count(r["old"])
        if n == 0:
            return {"ok": False, "kind": "edit", "error": f"text not found: {r['old'][:80]}"}
        raw = raw.replace(r["old"], r["new"])
        counts.append(n)
    if d.get("append") and d["append"] not in raw:
        raw = raw.rstrip() + "\n\n" + d["append"]
    st, res, _ = wp("POST", f"{typ}/{item['id']}", {"content": raw}, auth)
    ok = st in (200, 201)
    return {"ok": ok, "kind": "edit", "url": item.get("link"), "replaced": counts,
            "error": None if ok else f"{st} {str(res)[:300]}"}


# ---------------- LinkedIn ----------------
def post_linkedin(path):
    tok, author = os.environ.get("LINKEDIN_TOKEN"), os.environ.get("LINKEDIN_AUTHOR")
    if not (tok and author):
        return None
    text = open(path, encoding="utf-8").read().strip()
    data = {"author": author, "commentary": text, "visibility": "PUBLIC",
            "distribution": {"feedDistribution": "MAIN_FEED", "targetEntities": [], "thirdPartyDistributionChannels": []},
            "lifecycleState": "PUBLISHED", "isReshareDisabledByAuthor": False}
    st, res, hdr = http("POST", "https://api.linkedin.com/rest/posts", data, {
        "Authorization": f"Bearer {tok}", "X-Restli-Protocol-Version": "2.0.0",
        "LinkedIn-Version": os.environ.get("LINKEDIN_VERSION") or "202510"})
    ok = st == 201
    return {"ok": ok, "kind": "linkedin", "id": hdr.get("x-restli-id") if ok else None,
            "error": None if ok else f"{st} {str(res)[:300]}"}


def main():
    done = done_keys()
    waiting = []
    auth = wp_auth()
    for kind, pattern, fn in (("post", "seo/posts/*.md", publish_post), ("fix", "seo/fixes/*.json", apply_fix),
                              ("edit", "seo/edits/*.json", apply_edit)):
        for p in sorted(glob.glob(os.path.join(ROOT, pattern))):
            rel = os.path.relpath(p, ROOT)
            if rel in done:
                continue
            if not auth:
                waiting.append(f"{rel}: add WP_USER and WP_APP_PASSWORD secrets")
                continue
            try:
                rec = fn(p, auth)
            except Exception as e:
                rec = {"ok": False, "kind": kind, "error": repr(e)[:300]}
            rec["file"] = rel
            log(rec)
    linkedin_files = [] if os.environ.get("LINKEDIN_PAUSED", "1") == "1" else glob.glob(os.path.join(ROOT, "seo/linkedin/*.md"))
    for p in sorted(linkedin_files):  # paused by Surya 26 Dec 2026; set LINKEDIN_PAUSED=0 to resume
        rel = os.path.relpath(p, ROOT)
        if rel in done:
            continue
        try:
            rec = post_linkedin(p)
        except Exception as e:
            rec = {"ok": False, "kind": "linkedin", "error": repr(e)[:300]}
        if rec is None:
            waiting.append(f"{rel}: add LINKEDIN_TOKEN and LINKEDIN_AUTHOR secrets")
            continue
        rec["file"] = rel
        log(rec)
    os.makedirs(os.path.dirname(STATUS), exist_ok=True)
    wp_login = "no secrets"
    if auth:
        st, res, _ = wp("GET", "users/me?_fields=id", auth=auth)
        wp_login = "ok" if st == 200 else f"failed {st}"
    json.dump({"checked_at": now(), "wp_login": wp_login, "waiting": waiting}, open(STATUS, "w"), indent=1, ensure_ascii=False)
    print("waiting:", *waiting, sep="\n  ")


if __name__ == "__main__":
    main()
