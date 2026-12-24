"""YKS Predictor: 2025 katsayi modeli + 2026 yerleştirme dağılımı.
Katsayılar tahminidir; sıralamalar resmi kesin sonuç değildir.
Kaynaklar README yerine aşağıdaki URL'lerde belgelenmiştir.
"""
# Katsayı kaynağı: https://kazanimplus.com/yks-puan-hesaplama
# Sıralama kaynağı: https://ykskocluk.org/rehber/basari-sirasi-nedir
TYT = ["Türkçe", "Sosyal", "TYT Matematik", "TYT Fen"]
COEFF = {
 "TYT": (145.47, [2.827,2.988,3.279,2.525]),
 "SAY": (132.87,[1.20,1.27,1.39,1.07,2.89,2.46,2.53,2.61]),
 "EA": (129.34,[1.19,1.26,1.38,1.07,2.88,2.94,2.53,2.85]),
 "SÖZ": (129.61,[1.13,1.19,1.31,1.01,2.79,2.39,2.70,3.80,2.47,3.76,2.35]),
 "DİL": (105.89,[1.53,1.62,1.77,1.37,2.60]),
}
SUBJECTS = {
 "TYT": TYT,
 "SAY": TYT+["AYT Matematik","Fizik","Kimya","Biyoloji"],
 "EA": TYT+["AYT Matematik","Edebiyat","Tarih-1","Coğrafya-1"],
 "SÖZ": TYT+["Edebiyat","Tarih-1","Coğrafya-1","Tarih-2","Coğrafya-2","Felsefe","Din"],
 "DİL": TYT+["YDT Dil"],
}
LIMITS = dict(zip(SUBJECTS["SÖZ"],[40,20,40,20,24,10,10,11,11,6,6]))
LIMITS.update({"AYT Matematik":40,"Fizik":14,"Kimya":13,"Biyoloji":13,"YDT Dil":80})
# ÖSYM 2026 yerleştirme puanı eşiklerinde aday sayıları (ikincil kaynak).
RANKS = {
 530:[2045,3500,98,14,231],
 510:[8638,12887,394,69,942],
 490:[22600,27402,1118,221,2252],
 470:[45313,44919,2482,606,4241],
 450:[76021,63669,5299,1566,7472],
 430:[115071,83511,12363,4058,12254],
 410:[163211,105112,29700,10184,18566],
 390:[225038,129485,58772,22750,26352],
 370:[305570,157778,97839,45237,34585],
 350:[412011,191247,148570,82479,43129],
 330:[553526,232317,215631,140496,51784],
 310:[735519,282213,307918,223004,60948],
 290:[961261,344726,429479,333238,70670],
}
def net(dogru, yanlis, soru):
    if dogru < 0 or yanlis < 0 or dogru+yanlis > soru:
        raise ValueError("Doğru/yanlış sayısı geçersiz.")
    return dogru-yanlis/4

def puan(tur, netler, diploma, kirik=False):
    if not 0 <= diploma <= 100:
        raise ValueError("Diploma notu 0–100 arasında olmalı.")
    if len(netler)!=len(COEFF[tur][1]):
        raise ValueError("Net listesi uzunluğu yanlış.")
    for n, subject in zip(netler,SUBJECTS[tur]):
        if not -LIMITS[subject]/4 <= n <= LIMITS[subject]:
            raise ValueError(f"{subject} neti geçersiz.")
    if max(netler[0],netler[2]) < 0.5:
        return None
    if tur!="TYT" and max(netler[4:]) < 0.5:
        return None
    base, weights=COEFF[tur]
    ham=base+sum(n*w for n,w in zip(netler,weights))
    obp=max(250,diploma*5)
    katkı=obp*(0.06 if kirik else 0.12)
    return ham,obp,katkı,ham+katkı

def siralama(tur, yer):
    idx=list(COEFF).index(tur)
    points=sorted(RANKS,reverse=True)
    for high,low in zip(points,points[1:]):
        if low<=yer<=high:
            a,b=RANKS[high][idx],RANKS[low][idx]
            return round(a+(high-yer)/(high-low)*(b-a))
    return None  # Tablo dışında extrapolation yok.

def oku(mesaj,minimum,maximum):
    while True:
        try:
            x=float(input(mesaj).replace(",","."))
            if minimum<=x<=maximum:
                return x
        except ValueError:
            pass
        print(f"{minimum}–{maximum} arası sayı gir.")

def main():
    print("YKS Predictor | 2025 katsayı modeli + 2026 sıralama referansı")
    tur=input("TYT / SAY / EA / SÖZ / DİL: ").strip().upper().replace("SOZ","SÖZ").replace("DIL","DİL")
    if tur not in COEFF:
        print("Geçersiz puan türü."); return
    mode=input("Doğru/yanlış girişi mi? (e/h): ").strip().lower()=="e"
    nets=[]
    for s in SUBJECTS[tur]:
        limit=LIMITS[s]
        if mode:
            while True:
                d=oku(f"{s} doğru: ",0,limit)
                y=oku(f"{s} yanlış: ",0,limit)
                try:
                    nets.append(net(d,y,limit)); break
                except ValueError as e:
                    print(e)
        else:
            nets.append(oku(f"{s} net: ",-limit/4,limit))
    diploma=oku("Diploma notu: ",0,100)
    kirik=input("OBP yarıya düşecek mi? (e/h): ").lower()=="e"
    result=puan(tur,nets,diploma,kirik)
    if result is None:
        print("Puan hesaplanamadı (asgari net koşulu)."); return
    ham,obp,katki,yer=result
    print(f"Netler: {sum(nets):.2f} | Tahmini ham: {ham:.2f}")
    print(f"OBP: {obp:.2f} | Katkı: {katki:.2f} | Yerleştirme: {yer:.2f}")
    rank=siralama(tur,yer)
    print(f"2026 referans sıralama: {rank:,}" if rank is not None else "Sıralama: referans tablosunun dışında.")
    print("Tahmindir; ÖSYM sonucu değildir. Katsayı ve sıra yılları farklıdır.")

if __name__=="__main__":
    main()
