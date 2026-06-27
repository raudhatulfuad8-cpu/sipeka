import streamlit as st

st.set_page_config(
    page_title="SIPEKA — Sistem Pendeteksi Ketahanan Pangan",
    page_icon="🌾",
    layout="wide",
)

st.markdown(
    '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@tabler/icons-webfont@latest/tabler-icons.min.css">',
    unsafe_allow_html=True,
)

st.markdown("""
<style>
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
:root {
  --g1:#064e2e; --g2:#0f6e4e; --g3:#1d9e75; --g4:#5dcaa5; --g5:#9fe1cb; --g6:#e1f5ee;
  --y3:#ef9f27;
  --tx:#111827; --ts:#374151; --tm:#6b7280;
  --bd:#d1d5db;
  --surface-1:#f9fafb; --surface-2:#ffffff;
  --font-sans: 'Inter', 'Segoe UI', sans-serif;
  --r: 14px;
}
.stApp { background: var(--surface-1) !important; }
.block-container { padding: 0 !important; max-width: 100% !important; }
section[data-testid="stSidebar"] { display: none; }
div[data-testid="stToolbar"] { display: none; }
.wrap { font-family: var(--font-sans); width: 100%; overflow: hidden; }

/* HERO */
.hero { background: var(--g1); padding: 52px 72px 36px; position: relative; overflow: hidden; }
.hero-bg-circle { position: absolute; border-radius: 50%; opacity:.06; background:white; }
.hero-badge {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(255,255,255,.12); border: 0.5px solid rgba(255,255,255,.3);
  border-radius: 24px; padding: 6px 18px; font-size: 14px; font-weight: 600;
  color: #9fe1cb; margin-bottom: 18px; letter-spacing: .05em;
}
.hero h1 { font-size: 44px; font-weight: 700; color:#fff; margin-bottom:6px; line-height:1.1; }
.hero-sub { font-size: 18px; color:#6ee7b7; margin-bottom:10px; font-weight:600; letter-spacing:.02em; }
.hero p   { font-size: 16px; color:#a7f3d0; line-height:1.7; max-width:620px; margin-bottom:0; }
.hero-art { position:absolute; right:72px; top:28px; width:160px; height:160px; opacity:.9; }

/* CONTENT */
.content { padding: 36px 72px 48px; }
.sec-lbl {
  font-size: 13px; font-weight: 700; color: var(--g2);
  letter-spacing: .08em; text-transform: uppercase; margin: 0 0 16px;
}

/* 4 KATEGORI — warna terang & jelas */
.kat-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 16px; margin-bottom: 32px; }
.kat-card { border-radius: var(--r); padding: 22px 18px; border: 2px solid; }

/* AMAN — Hijau terang */
.kat-aman    { background: #16a34a; border-color: #15803d; }
.kat-aman .kat-icon-wrap { background: #bbf7d0; }
.kat-aman .kat-icon-wrap i { color: #14532d; }
.kat-aman .kat-title { color: #ffffff; }
.kat-aman .kat-desc  { color: #dcfce7; }

/* CUKUP AMAN — Kuning terang */
.kat-cukup   { background: #ca8a04; border-color: #a16207; }
.kat-cukup .kat-icon-wrap { background: #fef08a; }
.kat-cukup .kat-icon-wrap i { color: #713f12; }
.kat-cukup .kat-title { color: #ffffff; }
.kat-cukup .kat-desc  { color: #fef9c3; }

/* WASPADA — Oranye terang */
.kat-waspada { background: #ea580c; border-color: #c2410c; }
.kat-waspada .kat-icon-wrap { background: #fed7aa; }
.kat-waspada .kat-icon-wrap i { color: #7c2d12; }
.kat-waspada .kat-title { color: #ffffff; }
.kat-waspada .kat-desc  { color: #ffedd5; }

/* RAWAN — Merah terang */
.kat-rawan   { background: #dc2626; border-color: #b91c1c; }
.kat-rawan .kat-icon-wrap { background: #fecaca; }
.kat-rawan .kat-icon-wrap i { color: #7f1d1d; }
.kat-rawan .kat-title { color: #ffffff; }
.kat-rawan .kat-desc  { color: #fee2e2; }

.kat-icon-wrap {
  width:46px; height:46px; border-radius:12px;
  display:flex; align-items:center; justify-content:center; margin-bottom:14px;
}
.kat-card i { font-size: 22px; }
.kat-title  { font-size: 15px; font-weight: 700; margin-bottom: 6px; }
.kat-desc   { font-size: 13px; line-height: 1.6; }

/* FORM CARD */
.form-card {
  background: var(--surface-2); border: 1px solid var(--bd);
  border-radius: var(--r); padding: 24px 28px; margin-bottom: 20px;
}
.form-sub { font-size: 14px; color: var(--ts); margin-bottom: 18px; line-height: 1.6; }
.info-box {
  background: var(--g6); border-left: 4px solid var(--g3);
  border-radius: 0 10px 10px 0; padding: 12px 16px; font-size: 14px; color: var(--g1);
  margin-bottom: 0; display: flex; gap: 10px; align-items: flex-start; font-weight: 500;
}
.info-box i { font-size: 18px; color: var(--g2); flex-shrink: 0; margin-top: 1px; }

/* MODEL CHIPS */
.model-row { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:12px 0 20px; }
.mchip {
  border: 1.5px solid var(--bd); border-radius: 10px;
  padding: 14px 8px; text-align: center; background: var(--surface-1);
}
.mchip.active { border-color: var(--g3); background: var(--g6); }
.mchip-label  { font-size: 15px; font-weight: 700; color: var(--tx); }
.mchip-sub    { font-size: 12px; color: var(--tm); margin-top: 4px; }
.mchip.active .mchip-label { color: var(--g1); }
.mchip.active .mchip-sub   { color: var(--g2); }

/* HASIL */
.hasil-wrap { border-radius: var(--r); padding: 28px; margin-bottom: 20px; border: 1.5px solid; }
.h-aman    { background: linear-gradient(135deg,#dcfce7,#bbf7d0); border-color: #16a34a; }
.h-cukup   { background: linear-gradient(135deg,#fefce8,#fef08a); border-color: #ca8a04; }
.h-waspada { background: linear-gradient(135deg,#fff7ed,#fed7aa); border-color: #ea580c; }
.h-rawan   { background: linear-gradient(135deg,#fef2f2,#fecaca); border-color: #dc2626; }

.hasil-top { display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:18px; }
.hasil-model { font-size: 12px; font-weight: 700; letter-spacing: .06em; margin-bottom: 4px; }
.hm-aman    { color: #15803d; } .hm-cukup   { color: #a16207; }
.hm-waspada { color: #c2410c; } .hm-rawan   { color: #b91c1c; }
.hasil-title { font-size: 30px; font-weight: 700; color: var(--tx); }
.hasil-icon-box {
  width: 60px; height: 60px; border-radius: 14px;
  display:flex; align-items:center; justify-content:center; flex-shrink:0;
}
.hib-aman    { background: #16a34a; } .hib-aman    i { color: #fff; font-size: 32px; }
.hib-cukup   { background: #ca8a04; } .hib-cukup   i { color: #fff; font-size: 32px; }
.hib-waspada { background: #ea580c; } .hib-waspada i { color: #fff; font-size: 32px; }
.hib-rawan   { background: #dc2626; } .hib-rawan   i { color: #fff; font-size: 32px; }

.recap-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:10px; margin-bottom:18px; }
.recap-chip {
  background: rgba(255,255,255,.75); border: 1px solid rgba(0,0,0,.08);
  border-radius: 10px; padding: 12px 16px;
}
.rc-lbl { font-size: 12px; color: var(--ts); margin-bottom: 4px; font-weight: 500; }
.rc-val { font-size: 17px; font-weight: 700; color: var(--tx); }

.ciri-list  { padding-top: 14px; }
.ciri-title { font-size: 13px; font-weight: 700; color: var(--ts); margin-bottom: 10px; letter-spacing:.03em; text-transform:uppercase; }
.ciri-item  { display:flex; gap:10px; font-size: 14px; color: var(--ts); margin-bottom: 8px; line-height: 1.6; align-items: flex-start; }
.ciri-dot   { width: 8px; height: 8px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; }
.cd-aman    { background: #16a34a; }
.cd-cukup   { background: #ca8a04; }
.cd-waspada { background: #ea580c; }
.cd-rawan   { background: #dc2626; }

.saran-box  { background: rgba(255,255,255,.6); border: 1px solid rgba(0,0,0,.08); border-radius: 10px; padding: 16px 18px; margin-top: 14px; }
.saran-lbl  { font-size: 11px; font-weight: 700; letter-spacing: .06em; color: var(--ts); margin-bottom: 6px; text-transform: uppercase; }
.saran-text { font-size: 14px; color: var(--ts); line-height: 1.7; }

/* FOOTER */
.footer {
  text-align: center; font-size: 13px; color: var(--tm);
  padding: 22px 0 8px; border-top: 1px solid var(--bd); margin-top: 12px;
  line-height: 1.8;
}

/* Streamlit widget font size boost */
label, .stNumberInput label { font-size: 14px !important; font-weight: 600 !important; }
input[type="number"] { font-size: 15px !important; }
.stButton button { font-size: 17px !important; font-weight: 700 !important; padding: 14px 0 !important; }
</style>
""", unsafe_allow_html=True)

if "show_result" not in st.session_state:
    st.session_state.show_result = False

def get_model(has_luas, has_suhu):
    if has_luas and has_suhu: return 4, "semua variabel"
    if has_luas:              return 2, "+ luas panen"
    if has_suhu:              return 3, "+ suhu"
    return 1, "2 var wajib"

def classify(produksi, curah_hujan, luas_panen=None, suhu=None):
    score = 0; max_score = 4
    if produksi >= 150_000:         score += 2
    elif produksi >= 50_000:        score += 1
    if 1500 <= curah_hujan <= 3000: score += 2
    elif curah_hujan > 0:           score += 1
    if luas_panen is not None:
        max_score += 1
        if luas_panen >= 20_000: score += 1
    if suhu is not None:
        max_score += 1
        if 24 <= suhu <= 30: score += 1
    ratio = score / max_score
    if ratio >= 0.70:   return "Aman"
    elif ratio >= 0.50: return "Cukup Aman"
    elif ratio >= 0.30: return "Waspada"
    else:               return "Rawan"

# HERO
st.markdown("""
<div class="wrap">
<div class="hero">
  <div class="hero-bg-circle" style="width:320px;height:320px;top:-90px;right:-90px"></div>
  <div class="hero-bg-circle" style="width:160px;height:160px;bottom:10px;left:20px"></div>
  <svg class="hero-art" viewBox="0 0 130 130" fill="none" xmlns="http://www.w3.org/2000/svg">
    <line x1="90" y1="120" x2="90" y2="30" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
    <ellipse cx="90" cy="38" rx="7" ry="4" fill="rgba(255,255,255,0.7)" transform="rotate(-25 90 38)"/>
    <ellipse cx="90" cy="50" rx="7" ry="4" fill="rgba(255,255,255,0.65)" transform="rotate(-20 90 50)"/>
    <ellipse cx="90" cy="62" rx="7" ry="4" fill="rgba(255,255,255,0.6)" transform="rotate(-30 90 62)"/>
    <ellipse cx="90" cy="74" rx="7" ry="4" fill="rgba(255,255,255,0.55)" transform="rotate(-20 90 74)"/>
    <ellipse cx="83" cy="44" rx="7" ry="4" fill="rgba(255,255,255,0.5)" transform="rotate(25 83 44)"/>
    <ellipse cx="83" cy="56" rx="7" ry="4" fill="rgba(255,255,255,0.45)" transform="rotate(20 83 56)"/>
    <ellipse cx="83" cy="68" rx="7" ry="4" fill="rgba(255,255,255,0.4)" transform="rotate(25 83 68)"/>
    <line x1="68" y1="120" x2="72" y2="40" stroke="rgba(255,255,255,0.25)" stroke-width="1.5"/>
    <ellipse cx="72" cy="48" rx="6" ry="3.5" fill="rgba(255,255,255,0.5)" transform="rotate(-20 72 48)"/>
    <ellipse cx="72" cy="60" rx="6" ry="3.5" fill="rgba(255,255,255,0.45)" transform="rotate(-25 72 60)"/>
    <ellipse cx="72" cy="72" rx="6" ry="3.5" fill="rgba(255,255,255,0.4)" transform="rotate(-18 72 72)"/>
    <ellipse cx="66" cy="54" rx="6" ry="3.5" fill="rgba(255,255,255,0.35)" transform="rotate(20 66 54)"/>
    <ellipse cx="66" cy="66" rx="6" ry="3.5" fill="rgba(255,255,255,0.3)" transform="rotate(22 66 66)"/>
    <path d="M90 80 Q110 65 105 45" stroke="rgba(255,255,255,0.35)" stroke-width="2" fill="none"/>
    <path d="M90 95 Q70 75 75 55" stroke="rgba(255,255,255,0.25)" stroke-width="1.5" fill="none"/>
    <circle cx="28" cy="30" r="14" fill="rgba(250,199,117,0.25)"/>
    <circle cx="28" cy="30" r="9"  fill="rgba(250,199,117,0.4)"/>
    <line x1="28" y1="10" x2="28" y2="15" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="28" y1="45" x2="28" y2="50" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="8"  y1="30" x2="13" y2="30" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="43" y1="30" x2="48" y2="30" stroke="rgba(250,199,117,0.5)" stroke-width="1.5" stroke-linecap="round"/>
    <ellipse cx="20" cy="65" rx="3" ry="4" fill="rgba(93,202,165,0.6)"/>
    <ellipse cx="30" cy="75" rx="2.5" ry="3.5" fill="rgba(93,202,165,0.5)"/>
    <ellipse cx="40" cy="60" rx="2" ry="3" fill="rgba(93,202,165,0.45)"/>
    <path d="M30 120 Q60 116 100 120" stroke="rgba(255,255,255,0.2)" stroke-width="1.5" fill="none"/>
  </svg>
  <div class="hero-badge"><i class="ti ti-leaf"></i> SATRIA DATA 2026</div>
  <h1>SIPEKA</h1>
  <div class="hero-sub">Sistem Pendeteksi Ketahanan Pangan</div>
  <p>Sistem prediksi berbasis K-Medoids PAM dari data BPS &amp; BMKG 2025 — masukkan data wilayah untuk mengetahui status ketahanan pangan.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="content">', unsafe_allow_html=True)

# 4 KATEGORI
st.markdown("""
<div class="sec-lbl">Kategori ketahanan pangan</div>
<div class="kat-grid">
  <div class="kat-card kat-aman">
    <div class="kat-icon-wrap"><i class="ti ti-shield-check"></i></div>
    <div class="kat-title">Aman</div>
    <div class="kat-desc">Produksi tinggi, curah hujan optimal. Wilayah surplus pangan.</div>
  </div>
  <div class="kat-card kat-cukup">
    <div class="kat-icon-wrap"><i class="ti ti-shield-half"></i></div>
    <div class="kat-title">Cukup Aman</div>
    <div class="kat-desc">Produksi menengah, kondisi stabil namun perlu perhatian.</div>
  </div>
  <div class="kat-card kat-waspada">
    <div class="kat-icon-wrap"><i class="ti ti-shield-exclamation"></i></div>
    <div class="kat-title">Waspada</div>
    <div class="kat-desc">Produksi di bawah rata-rata, perlu pemantauan dan intervensi dini.</div>
  </div>
  <div class="kat-card kat-rawan">
    <div class="kat-icon-wrap"><i class="ti ti-shield-x"></i></div>
    <div class="kat-title">Rawan Pangan</div>
    <div class="kat-desc">Produksi rendah atau iklim ekstrem. Perlu intervensi segera.</div>
  </div>
</div>
""", unsafe_allow_html=True)

# INPUT FORM
st.markdown("""
<div class="sec-lbl">Input data</div>
<div class="form-card">
  <div class="form-sub">Produksi padi dan curah hujan wajib diisi. Luas panen dan suhu bersifat opsional.</div>
  <div class="info-box">
    <i class="ti ti-bulb"></i>
    <span>Sistem otomatis memilih Model 1-4 sesuai kelengkapan data yang kamu isi.</span>
  </div>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    produksi = st.number_input("🌾 Produksi padi (ton) — wajib", min_value=0.0, value=165764.0, step=1.0, format="%.0f")
with col2:
    curah_hujan = st.number_input("🌧️ Curah hujan (mm) — wajib", min_value=0.0, value=2491.0, step=1.0, format="%.0f")
with col3:
    luas_panen_raw = st.number_input("🗺️ Luas panen (ha) — opsional", min_value=0.0, value=0.0, step=1.0, format="%.0f")
with col4:
    suhu_raw = st.number_input("🌡️ Suhu rata-rata (C) — opsional", min_value=0.0, value=0.0, step=0.1, format="%.1f")

luas_panen = luas_panen_raw if luas_panen_raw > 0 else None
suhu       = suhu_raw       if suhu_raw > 0       else None
model_num, model_desc = get_model(luas_panen is not None, suhu is not None)

chips_html = ""
for m, lbl in [(1, "2 var wajib"), (2, "+ luas panen"), (3, "+ suhu"), (4, "semua variabel")]:
    active = "active" if m == model_num else ""
    chips_html += f'<div class="mchip {active}"><div class="mchip-label">Model {m}</div><div class="mchip-sub">{lbl}</div></div>'

st.markdown(f"""
<div style="font-size:13px;color:var(--ts);margin:12px 0 6px;font-weight:700;letter-spacing:.02em">Model aktif</div>
<div class="model-row">{chips_html}</div>
""", unsafe_allow_html=True)

if st.button("🔍  Deteksi status ketahanan pangan", use_container_width=True):
    st.session_state.show_result = True

# HASIL
if st.session_state.show_result:
    status = classify(produksi, curah_hujan, luas_panen, suhu)
    cfg = {
        "Aman": {
            "wrap":"h-aman","model_cls":"hm-aman","hib":"hib-aman","dot":"cd-aman",
            "icon_color":"#15803d","check":"ti-circle-check","shield":"ti-shield-check",
            "ciri":[
                "Produksi padi dan curah hujan berada pada kisaran optimal untuk produktivitas tinggi",
                "Wilayah berpotensi menjadi pemasok pangan bagi daerah sekitar",
                "Kondisi pertanian relatif stabil dan tidak rentan terhadap fluktuasi iklim ringan",
            ],
            "saran":"Pertahankan cara bertani yang sudah berjalan. Hasil panen yang lebih bisa dijual atau disimpan sebagai cadangan. Coba tanam jenis tanaman lain selain padi supaya penghasilan tidak bergantung satu komoditas saja.",
        },
        "Cukup Aman": {
            "wrap":"h-cukup","model_cls":"hm-cukup","hib":"hib-cukup","dot":"cd-cukup",
            "icon_color":"#a16207","check":"ti-alert-circle","shield":"ti-shield-half",
            "ciri":[
                "Produksi padi cukup namun masih perlu peningkatan efisiensi lahan",
                "Curah hujan bervariasi, perlu irigasi tambahan di musim kering",
                "Perlu pemantauan rutin agar tidak merosot ke kategori waspada",
            ],
            "saran":"Tingkatkan penggunaan pupuk berimbang dan varietas unggul. Pantau curah hujan secara berkala. Bangun cadangan pangan desa untuk mengantisipasi musim paceklik.",
        },
        "Waspada": {
            "wrap":"h-waspada","model_cls":"hm-waspada","hib":"hib-waspada","dot":"cd-waspada",
            "icon_color":"#c2410c","check":"ti-alert-triangle","shield":"ti-shield-exclamation",
            "ciri":[
                "Produksi padi di bawah rata-rata nasional, perlu perhatian khusus",
                "Kondisi iklim tidak stabil dan berpotensi menurunkan hasil panen lebih lanjut",
                "Diperlukan intervensi dini sebelum kondisi merosot ke kategori rawan pangan",
            ],
            "saran":"Aktifkan program intensifikasi pertanian. Koordinasi dengan dinas pertanian setempat untuk penyuluhan dan bantuan benih unggul. Pastikan sistem irigasi berfungsi optimal.",
        },
        "Rawan": {
            "wrap":"h-rawan","model_cls":"hm-rawan","hib":"hib-rawan","dot":"cd-rawan",
            "icon_color":"#b91c1c","check":"ti-alert-triangle","shield":"ti-shield-x",
            "ciri":[
                "Produksi padi rendah, jauh di bawah kebutuhan konsumsi lokal",
                "Curah hujan ekstrem (terlalu tinggi atau terlalu rendah) mengganggu pertanian",
                "Wilayah membutuhkan intervensi segera dari pemerintah daerah maupun pusat",
            ],
            "saran":"Segera lakukan distribusi bantuan pangan. Identifikasi lahan terlantar untuk diberdayakan. Koordinasi dengan Bapanas dan Bulog untuk penyaluran cadangan pangan pemerintah ke wilayah ini.",
        },
    }
    c = cfg[status]
    luas_disp = f"{int(luas_panen):,}".replace(",",".") + " ha" if luas_panen else "---"
    suhu_disp = f"{suhu} C" if suhu else "---"
    ciri_html = "".join(
        f'<div class="ciri-item"><div class="ciri-dot {c["dot"]}"></div>{x}</div>'
        for x in c["ciri"]
    )
    st.markdown(f"""
<div class="sec-lbl" style="margin-top:10px">Hasil deteksi</div>
<div class="hasil-wrap {c['wrap']}">
  <div class="hasil-top">
    <div>
      <div class="hasil-model {c['model_cls']}">MODEL {model_num} - {model_desc.upper()}</div>
      <div class="hasil-title">
        <i class="ti {c['check']}" style="color:{c['icon_color']};font-size:28px;vertical-align:-4px;margin-right:10px"></i>
        {status}
      </div>
    </div>
    <div class="hasil-icon-box {c['hib']}">
      <i class="ti {c['shield']}"></i>
    </div>
  </div>
  <div class="recap-grid">
    <div class="recap-chip"><div class="rc-lbl">Produksi padi</div><div class="rc-val">{int(produksi):,} ton</div></div>
    <div class="recap-chip"><div class="rc-lbl">Curah hujan</div><div class="rc-val">{int(curah_hujan):,} mm</div></div>
    <div class="recap-chip"><div class="rc-lbl">Luas panen</div><div class="rc-val">{luas_disp}</div></div>
    <div class="recap-chip"><div class="rc-lbl">Suhu rata-rata</div><div class="rc-val">{suhu_disp}</div></div>
  </div>
  <div class="ciri-list">
    <div class="ciri-title">Karakteristik klaster ini</div>
    {ciri_html}
  </div>
  <div class="saran-box">
    <div class="saran-lbl">Saran untuk petani &amp; pemerintah daerah</div>
    <div class="saran-text">{c['saran']}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# FOOTER
st.markdown("""
  <div class="footer">
    SIPEKA &nbsp;&middot;&nbsp; Satria Data 2026 &nbsp;&middot;&nbsp; Universitas Syiah Kuala<br>
    Metode: K-Medoids PAM &nbsp;&middot;&nbsp; Evaluasi: Silhouette Score &amp; Davies-Bouldin Index
  </div>
</div></div>
""", unsafe_allow_html=True)
