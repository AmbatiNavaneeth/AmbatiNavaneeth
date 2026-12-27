import os, json, urllib.request
from datetime import datetime, timezone
USER=os.getenv("GH_PROFILE_USER","AmbatiNavaneeth")
TOKEN=os.environ["GH_TOKEN"]
def svg(title, eyebrow, rows, height=260, width=1000):
    body="".join(f'<circle cx="48" cy="{150+i*38}" r="4" fill="#2f55ff"/><text x="66" y="{157+i*38}" font-family="Arial" font-size="19" fill="#111">{r}</text>' for i,r in enumerate(rows))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}"><rect width="100%" height="100%" rx="18" fill="#f3f3f1"/><text x="34" y="42" font-family="monospace" font-size="13" letter-spacing="2" fill="#6e6e73">{eyebrow}</text><text x="34" y="98" font-family="Arial" font-size="32" font-weight="800" fill="#111">{title}</text><path d="M34 119H966" stroke="#d0d0cb"/>{body}<text x="966" y="{height-16}" text-anchor="end" font-family="monospace" font-size="11" fill="#6e6e73">UPDATED {datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")}</text></svg>'
def card(title, body, height=150):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}"><rect width="1000" height="{height}" rx="18" fill="#f3f3f1"/>{body}</svg>'
def main():
    os.makedirs("cards",exist_ok=True)
    titles=[("about","ABOUT ME","01"),("stack","TECH STACK","02"),("cycle","CONTRIBUTION CYCLE","03"),("coding","WHAT I'M BUILDING","04"),("contact","GET IN TOUCH","05")]
    for key,label,num in titles:
        light=f'<text x="34" y="42" font-family="monospace" font-size="13" letter-spacing="3" fill="#6e6e73">NAVANEETH / PROFILE SYSTEM</text><text x="34" y="103" font-family="Arial" font-size="43" font-weight="800" fill="#111">{label}</text><text x="965" y="100" text-anchor="end" font-family="monospace" font-size="18" fill="#2f55ff">{num}</text><path d="M34 130H966" stroke="#ccc"/><path d="M34 130H240" stroke="#2f55ff" stroke-width="5"/>'
        dark=f'<rect width="1000" height="150" rx="18" fill="#11131a"/><text x="34" y="42" font-family="monospace" font-size="13" letter-spacing="3" fill="#9ba3b4">NAVANEETH / PROFILE SYSTEM</text><text x="34" y="103" font-family="Arial" font-size="43" font-weight="800" fill="#f3f3f1">{label}</text><text x="965" y="100" text-anchor="end" font-family="monospace" font-size="18" fill="#6b8cff">{num}</text><path d="M34 130H966" stroke="#333844"/><path d="M34 130H240" stroke="#4c72ff" stroke-width="5"/>'
        open(f"cards/title-{key}-light.svg","w").write(card(label,light))
        open(f"cards/title-{key}-dark.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="150" viewBox="0 0 1000 150">{dark}</svg>')
    open("cards/about.svg","w").write(svg("Python · Full-Stack · AI Engineering","PROFILE / AMBATI NAVANEETH",[
      "B.Tech in Information Technology — 2026 graduate",
      "Focused on Python backend development and full-stack engineering",
      "Building with Django, Django REST Framework, FastAPI and React",
      "Working with LLM integrations, RAG pipelines, embeddings and semantic search",
      "Learning through practical projects and implementation",
      "Interested in Python, Backend, Full-Stack and AI Engineering roles"],height=390))
    groups=[("BACKEND","Python · Django · Django REST Framework · FastAPI"),("FRONTEND","JavaScript · TypeScript · React · Angular · HTML5 · CSS3 · Vite"),("DATABASES & VECTOR STORES","MySQL · SQLite · MongoDB · Qdrant · ChromaDB"),("AI / GENAI","LLM Integration · RAG Pipelines · Embeddings · Prompt Engineering · Groq · Faster-Whisper · Instructor · Pydantic"),("TOOLS","Git · GitHub · Docker · Postman · SQLAlchemy")]
    rows="".join(f'<text x="34" y="{80+i*82}" font-family="monospace" font-size="15" font-weight="700" fill="#2f55ff">{a}</text><text x="34" y="{111+i*82}" font-family="Arial" font-size="18" fill="#111">{b}</text><path d="M34 {129+i*82}H966" stroke="#d0d0cb"/>' for i,(a,b) in enumerate(groups))
    open("cards/techstack.svg","w").write(card("","<text x=\"34\" y=\"38\" font-family=\"monospace\" font-size=\"13\" fill=\"#6e6e73\">TECHNICAL TOOLKIT / DOCUMENTED STACK</text>"+rows,470).replace("> </text>","</text>"))
    projects=[
      ("servicehub","SERVICE HUB","Home-services marketplace to discover providers, compare services, read reviews and book services.","Python · Django · MySQL · JavaScript","#2f55ff"),
      ("taskflow","TASKFLOW","Project management with JWT authentication, task workflows and centralized PBAC permissions.","Django REST · React · MySQL · Docker","#ef7b36"),
      ("ai-finops","AI FINOPS & GUARDRAIL","OpenAI-compatible middleware with semantic caching, model routing, session guardrails and token budgets.","FastAPI · Groq · Qdrant · FastEmbed · SQLite","#8b5cf6"),
      ("ingestion-firewall","STRUCTURED INGESTION FIREWALL","AI support workflow that validates messages, classifies intent, extracts structured data and maintains conversation memory.","FastAPI · Groq · Instructor · Pydantic · Supabase · React","#dc4b4b"),
      ("youtube-rag","YOUTUBE LECTURE RAG","Transcribes lecture playlists, retrieves relevant segments and answers with timestamp citations in English and Hinglish.","Python · FastAPI · Faster-Whisper · BGE-M3 · Qdrant · Groq","#d3a11e"),
      ("v9-furniture","V9 HOME FURNITURE","Responsive business website for V9 Home Furniture.","React · JavaScript · CSS3","#278d69")]
    for slug,name,desc,stack,color in projects:
        body=f'<rect width="1000" height="210" rx="18" fill="#f3f3f1"/><rect width="10" height="210" rx="5" fill="{color}"/><text x="32" y="38" font-family="monospace" font-size="12" fill="#6e6e73">FEATURED REPOSITORY / {slug.upper()}</text><text x="32" y="82" font-family="Arial" font-size="28" font-weight="800" fill="#111">{name}</text><text x="32" y="119" font-family="Arial" font-size="17" fill="#222">{desc}</text><text x="32" y="164" font-family="monospace" font-size="15" fill="#2f55ff">{stack}</text><text x="968" y="194" text-anchor="end" font-family="monospace" font-size="11" fill="#6e6e73">OPEN REPOSITORY ↗</text>'
        open(f"cards/repo-{slug}.svg","w").write(card(name,body,210))
    open("cards/contact.svg","w").write(svg("Let's build something useful.","CONTACT / COLLABORATION",["Python · Backend · Full-Stack · AI Engineering","ambatinavaneeth9@gmail.com","LinkedIn: linkedin.com/in/ambatinevaneeth/"],height=240))
    for name,label,sub in [("github","GitHub","VIEW REPOSITORIES"),("linkedin","LinkedIn","CONNECT"),("email","Email","SEND A MESSAGE"),("leetcode","LeetCode","CODING PROFILE")]:
        body=f'<rect width="240" height="84" rx="13" fill="#f3f3f1" stroke="#d2d2ce"/><text x="120" y="37" text-anchor="middle" font-family="Arial" font-size="19" font-weight="700" fill="#111">{label}</text><text x="120" y="60" text-anchor="middle" font-family="monospace" font-size="12" fill="#2f55ff">{sub}</text>'
        open(f"cards/btn-{name}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="240" height="84" viewBox="0 0 240 84">{body}</svg>')
    open("cards/views.svg","w").write(svg("Thanks for stopping by","PROFILE REACH",["Explore the repositories to see what I'm building.","Profile views are shown by the counter badge in the README."],height=180))
    payload=json.dumps({"query":"query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}} repositories(ownerAffiliations:OWNER,first:100){totalCount nodes{stargazerCount primaryLanguage{name}}}}}","variables":{"login":USER}}).encode()
    req=urllib.request.Request("https://api.github.com/graphql",data=payload,headers={"Authorization":"Bearer "+TOKEN,"Content-Type":"application/json","User-Agent":"profile-cards"})
    with urllib.request.urlopen(req,timeout=30) as r: u=json.load(r)["data"]["user"]
    cal=u["contributionsCollection"]["contributionCalendar"]; days=[d for w in cal["weeks"] for d in w["contributionDays"]]
    peak=max([d["contributionCount"] for d in days] or [0]); active=sum(d["contributionCount"]>0 for d in days)
    rects=[]; fills=["#e4e4e1","#c6d4ff","#8eaaff","#557dff","#2f55ff"]; maxc=max(1,peak)
    for wi,w in enumerate(cal["weeks"]):
        for di,d in enumerate(w["contributionDays"]):
            n=d["contributionCount"]; level=0 if n==0 else min(4,1+int(4*n/maxc))
            rects.append(f'<rect x="{34+wi*15}" y="{67+di*15}" width="11" height="11" rx="2" fill="{fills[level]}"><title>{d["date"]}: {n} contributions</title></rect>')
    heat=f'<rect width="1000" height="190" rx="18" fill="#f3f3f1"/><text x="34" y="35" font-family="monospace" font-size="13" fill="#6e6e73">GITHUB CONTRIBUTIONS / YEAR VIEW</text><text x="34" y="58" font-family="Arial" font-size="18" font-weight="700" fill="#111">{cal["totalContributions"]} contributions</text>{"".join(rects)}'
    open("cards/heatmap.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="190" viewBox="0 0 1000 190">{heat}</svg>')
    open("cards/activity.svg","w").write(svg("Contribution rhythm","ACTIVITY / LAST 12 MONTHS",[f"Total contributions: {cal['totalContributions']}",f"Active contribution days: {active}",f"Peak contributions in one day: {peak}"],height=250))
    langs={}
    for r in u["repositories"]["nodes"]:
        lang=(r.get("primaryLanguage") or {}).get("name")
        if lang: langs[lang]=langs.get(lang,0)+1
    top=" · ".join(f"{k} ({v})" for k,v in sorted(langs.items(),key=lambda x:x[1],reverse=True)[:4]) or "No public language data"
    stars=sum(r["stargazerCount"] for r in u["repositories"]["nodes"])
    open("cards/analytics.svg","w").write(svg("Tech journey analytics","PUBLIC REPOSITORY SNAPSHOT",[f"Owned public repositories: {u['repositories']['totalCount']}",f"Stars across owned public repositories: {stars}",f"Top repository languages: {top}"],height=250))
if __name__=="__main__": main()
