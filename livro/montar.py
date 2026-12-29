"""Gera o PDF e o DOCX do livro. Uso: python3 montar.py"""
import glob,re,subprocess,pathlib,html
from pypdf import PdfReader,PdfWriter
R=pathlib.Path(__file__).resolve().parent
md="\n\n".join(open(f,encoding="utf8").read() for f in sorted(glob.glob(str(R/"capitulos/*.md"))))
tmp=R/"_miolo.md"; tmp.write_text(md,encoding="utf8")
FM="markdown-tex_math_dollars+smart"
corpo=subprocess.run(["pandoc","-f",FM,"-t","html5",str(tmp)],capture_output=True,text=True,check=True).stdout
corpo=re.sub(r"<colgroup>.*?</colgroup>","",corpo,flags=re.S)
tit=re.findall(r'<h1[^>]*?class="(\w+)"[^>]*>(.*?)</h1>',corpo,flags=re.S)
tit=[(c,re.sub(r"\s+"," ",html.unescape(re.sub("<.*?>","",t)))) for c,t in tit]
corpo=re.sub(r"(<h1[^>]*>Parte [IV]+) · ",r"\1<br>",corpo)
AVISO="Obra de finalidade educativa. Os casos narrados são fictícios; qualquer semelhança com pessoas ou processos reais é coincidência. O conteúdo não substitui a análise do caso concreto nem a consulta à legislação e à jurisprudência vigentes."
JS="""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [i,o] of [['_livro.html','_livro.pdf'],['capa.html','_capa.pdf']]){await p.goto('file://%s/'+i);await p.evaluate(()=>document.fonts.ready);await p.pdf({path:'%s/'+o,preferCSSPageSize:true,printBackground:true,outline:true,tagged:true})}
await b.close()})()"""%(R,R)
AUTOR="Everton Douglas Silva Pereira"
SUB="Como defender o inocente quando a palavra da vítima é a principal prova"
QUALIF="Advogado especialista em Direito Penal e Processual Penal pela Faculdade Legale"
def gera(pags):
    linhas="".join(f'<div class="{"sp" if c=="parte" else ""}"><span>{html.escape(t)}</span><span>{"" if c=="parte" else pags.get(t,"000")}</span></div>' for c,t in tit)
    (R/"_livro.html").write_text(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>O Limite da Palavra</title><link rel="stylesheet" href="estilo.css"></head><body>
<div class="rosto"><div class="t">O Limite<br>da Palavra</div><div class="s">{SUB}</div><div class="a">{AUTOR}</div><div class="q">{QUALIF}</div></div>
<div class="cred"><p>{AVISO}</p><p>Versão preliminar para revisão do autor.</p></div>
<div class="sum"><h1>Sumário</h1>{linhas}</div>{corpo}</body></html>''',encoding="utf8")
    subprocess.run(["node","-e",JS],check=True)
    r=PdfReader(R/"_livro.pdf"); pgs=[r.get_destination_page_number(x)+1 for x in r.outline if not isinstance(x,list)][1:]
    assert len(pgs)==len(tit)
    out={t:n for (c,t),n in zip(tit,pgs)}
    return out
a=gera({}); b=gera(a); assert a==b
w=PdfWriter(clone_from=str(R/"_livro.pdf"))
w.insert_page(PdfReader(R/"_capa.pdf").pages[0],0)
w.add_metadata({"/Title":"O Limite da Palavra","/Author":AUTOR,"/Subject":SUB}); w.write(R/"O-Limite-da-Palavra.pdf")
subprocess.run(["pdftoppm","-r","220","-png","-singlefile",str(R/"_capa.pdf"),str(R/"capa")],check=True)
# DOCX: capa + miolo editável
dx=re.sub(r"(?m)^(# .*?) \{\.\w+\}$",r"\1",md)
dx=re.sub(r"(?m)^::: (\w+)$",lambda m:'::: {custom-style="'+m[1].capitalize()+'"}',dx)
tmp.write_text(f"![](capa.png){{width=13cm}}\n\n**{AUTOR}**\n\n{QUALIF}\n\n{AVISO}\n\n"+dx,encoding="utf8")
subprocess.run(["pandoc","-f",FM,"-M","lang=pt-BR","--resource-path",str(R),str(tmp),"-o",str(R/"O-Limite-da-Palavra.docx")],check=True)
for f in R.glob("_*"): f.unlink()
print("páginas:",len(PdfReader(R/"O-Limite-da-Palavra.pdf").pages),"palavras:",len(md.split()))
