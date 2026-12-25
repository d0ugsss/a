"""Regras de Vale-Seco. Cada ação devolve um novo estado para preservar o rollback."""
from copy import deepcopy

LOCS = ("Casa", "Mercado", "Floresta", "Taverna", "Parque", "Casa abandonada")
START = (1, 1, 2, 2, 5, 15)
WARD = ("Linho e saia verde", "Avental do mercado", "Capa de viagem", "Vestido de festa")
INFO = {
"Rosa":(41,"Costureira","0000"),"Nivaldo":(47,"Pai de Mila","0100"),"Téo":(18,"Aprendiz","0330"),
"Bento":(44,"Peixeiro","113-"),"Tobias":(39,"Escrivão","11--"),"Anselmo":(58,"Médico","114-"),
"Ysolda":(34,"Herborista","2222"),"Cássio":(29,"Caçador","2232"),"Davi":(21,"Mensageiro","124-"),
"Rufino":(42,"Agenciador","-333"),"Beraldo":(50,"Taberneiro","3333"),"Soraia":(31,"Garçonete","4333"),
"Geraldo":(46,"Vigia","-444"),"Goraz":(63,"Guardião","4555"),"Aldric":(45,"Rei incógnito","--55"),
"Nino":(19,"Copista","555-")}
DATES = ("Cássio","Soraia","Davi","Ysolda")
CROWD = ("Lavradores","Viajantes","Soldados","Últimos clientes")
ITEMS = (("Lareira","Costura","Armário"),("Peixes","Fonte","Balança"),("Cabana","Ponte","Ervas"),("Balcão","Fogo","Freguesia"),("Banco","Fonte","Banhos"),("Janela","Passagem","Escrivaninha"))
WORK = (("Costurar bolsos",8,180),("Limpar peixe",11,240),("Separar ervas",9,180),("Servir mesas",12,240),("Vender bordados",8,150),("Copiar cartas",10,180))
CHAPTERS = ("A caderneta verde","O preço de um nome","A água da praça","O outro lado do vidro","A assinatura do rei")

def fresh():
    return dict(day=1,t=420,loc=0,due=400,coins=0,rep=0,mood=1,dress=0,
                bond={n:0 for n in INFO}, flags=set(),daily=set(),bag=["Contrato"],log=[],pairs=[],expect=None,style=0,
                lead="",visits={},lost=False)

def chapter(s):
    return 1+sum(s["day"]>=d for d in (2,5,9,15))

def shift(s):
    return sum(s["t"]>=m for m in (720,1080,1320))

def clock(s):
    return "%02d:%02d"%((s["t"]//60)%24,s["t"]%60)

def roster(s,loc=None,delay=0):
    if loc is None: loc=s["loc"]
    if s["day"]<START[loc] or s["t"]+delay>=1500: return []
    group=[]
    for i,(n,(_,_,routine)) in enumerate(INFO.items()):
        # Variação diária de até vinte minutos nas trocas de turno, estável após carregar.
        delta=((i*13+s["day"]*7)%5-2)*10
        pos=routine[sum(s["t"]+delay+delta>=m for m in (720,1080,1320))]
        if pos==str(loc) and not (n in ("Goraz","Nino","Aldric") and s["day"]<15):
            group.append(n)
    return group

def travel_ok(s,loc):
    return 0<=loc<len(LOCS) and s["day"]>=START[loc] and loc!=s["loc"] and s["t"]+15<1500

def travel(s,loc):
    if not travel_ok(s,loc):
        return s
    return change(s,15,loc=loc)

def destination(s,name):
    for i in range(len(LOCS)):
        if name in roster(s,i,0 if i==s["loc"] else 15):
            return i
    return None

def social(s,name):
    dest=destination(s,name)
    if dest is None:
        return "Indisponível"
    if dest==s["loc"]:
        return "Aqui agora"
    return LOCS[dest]+"  ·  15 min"

def work_reason(s):
    if ("job",s["loc"]) in s["daily"]:
        return "Turno concluído"
    if not income_ok(s):
        return "Expediente encerrado"
    return ""

def flag(s,k): return k in s["flags"]
def need(s):
    f=s["flags"]
    if s["day"]==1: return "Converse com sua família. A escritura está sobre a mesa."
    if "lente" not in f: return "Encontre Téo em casa de manhã ou na taverna à tarde."
    if "marca" not in f: return "Leve o vidro de Téo a Ysolda, na floresta."
    if s["day"]<5: return "A feira do parque abre no dia 5. Junte dinheiro e cultive amizades."
    if "agua" not in f: return "Examine a fonte do parque com o vidro de Téo."
    if s["day"]<9: return "As obras nos banhos terminam no dia 9. Pague a dívida na caderneta."
    if "molde" not in f: return "Visite os banhos do parque depois das 18h."
    if s["day"]<15: return "A passagem para o solar abre no dia 15."
    if "prova" not in f: return "Procure o livro original na escrivaninha da casa abandonada."
    if "sentenca" not in f: return "Mostre o livro a Aldric no solar à noite, depois das 18h30."
    return "O caso foi julgado. Acerte o saldo e escolha quando encerrar a história."

def rates(s):
    loc=s["loc"]
    title,pay,mins=WORK[loc]
    bonus=int(s["dress"]==(0,1,2,3,3,2)[loc])*2+int(s["rep"]>=4)+int(s["mood"]>=3)
    return title,pay+bonus,mins
def income_ok(s):
    return ("job",s["loc"]) not in s["daily"] and s["t"]+rates(s)[2]<=1500 and (s["loc"] not in (1,4) or s["t"]+rates(s)[2]<=1140)

def change(s,minutes=0,money=0,rep=0,mood=0,friend="",love=0,flag="",item="",once="",note="",rebate=0,style=0,**fields):
    u=deepcopy(s)
    u.update(fields)
    u["t"]+=minutes
    u["coins"]+=money
    assert u["coins"]>=0 and minutes>=0
    u["due"]=max(0,u["due"]-rebate)
    u["rep"]=max(-10,min(10,u["rep"]+rep))
    u["mood"]=max(-5,min(5,u["mood"]+mood))
    u["style"]+=style
    if friend: u["bond"][friend]=max(0,min(20,u["bond"][friend]+love))
    if flag: u["flags"].add(flag)
    if item and item not in u["bag"]: u["bag"].append(item)
    if once: u["daily"].add(once)
    if note: u["log"]=(["Dia %d   %s"%(s["day"],note)]+u["log"])[:6]
    return u

def work(s):
    assert income_ok(s)
    job,pay,minutes=rates(s)
    return change(s,minutes,pay,mood=-1,once=("job",s["loc"]),note=job+"   +%d moedas"%pay)

def pay(s,n):
    q=min(s["coins"],s["due"],n)
    return change(s,money=-q,rebate=q,note="Pagamento de %s moedas"%q)

def sleep(s):
    u=change(s,day=s["day"]+1,t=420,loc=0,daily=set(),mood=2)
    if s["mood"]>0: u["mood"]=min(5,s["mood"]+1)
    if u["expect"] and u["day"]>=u["expect"][1]: u["flags"].add("gravidez")
    return u

def outcome(s):
    if s["rep"] < -8: return "exilio"
    if flag(s,"venda") and s["due"]: return "venda"
    if s["due"]: return "partida"
    if flag(s,"publico") and s["rep"]>=4: return "conselho"
    if s["pairs"] and max(s["bond"][n] for n in s["pairs"])>=12: return "par"
    if flag(s,"oficina"): return "oficina"
    return "casa"
