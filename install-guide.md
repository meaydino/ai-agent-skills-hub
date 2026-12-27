# 🛠️ Kurulum Rehberi ve En İyi Pratikler (`install-guide.md`)

Bu rehber, **Antigravity**, **Claude Code**, **Cursor**, **Gemini CLI** ve **OpenAI Codex** gibi popüler AI coding agent araçlarında `SKILL.md` ve kural (rules) dosyalarının nasıl kurulacağını, CLI kurulum yöntemlerini ve **bağlam kirliliğini (context bloat)** önleme stratejilerini açıklar.

> ⬅️ Ana sayfa: [README.md](./README.md) | 📚 Tüm repolar: [CATEGORIES.md](./CATEGORIES.md)

---

## 📂 1. Araçlara Göre Proje Bazlı ve Global Klasör Yolları

Açık **[Agent Skills (`SKILL.md`)](https://github.com/agentskills/agentskills)** standardı sayesinde tek bir `SKILL.md` paketi, yalnızca doğru dizine yerleştirilerek birden fazla araçta çalışabilir.

| Araç | Proje Bazlı Skill Klasörü | Global Skill Klasörü | Proje / Global Kural & Talimat Dosyası |
| :--- | :--- | :--- | :--- |
| **Antigravity (VS Code / App)** | `.agents/skills/<skill>/SKILL.md` | `~/.gemini/antigravity/skills/<skill>/SKILL.md` *(veya `~/.gemini/config/skills/`)* | Proje: `.agents/rules/*.md`<br>Global: `~/.gemini/config/plugins/` |
| **Claude Code** | `.claude/skills/<skill>/SKILL.md` | `~/.claude/skills/<skill>/SKILL.md` | Proje: `CLAUDE.md` (veya `.claude/CLAUDE.md`)<br>Global: `~/.claude/CLAUDE.md` |
| **Cursor** | `.cursor/skills/<skill>/SKILL.md` | `~/.cursor/skills/<skill>/SKILL.md` | Proje: `.cursor/rules/*.mdc` *(eski: `.cursorrules`)*<br>Global: *Cursor Settings → Rules for AI* |
| **Gemini CLI** | `.gemini/skills/<skill>/SKILL.md` *(ve `.agents/skills/`)* | `~/.gemini/skills/<skill>/SKILL.md` | Proje: `GEMINI.md`<br>Global: `~/.gemini/GEMINI.md` |
| **OpenAI Codex** | `.agents/skills/<skill>/SKILL.md` | `~/.codex/skills/<skill>/SKILL.md` *(veya `~/.agents/skills/`)* | Proje: `AGENTS.md`<br>Global: `~/.codex/AGENTS.md` |

> 💡 **Çapraz Araç İpucu:** Birden fazla araçla (örneğin hem Antigravity hem Codex hem Gemini CLI) aynı repoda çalışıyorsanız, skill'lerinizi ortak standart olan `.agents/skills/` dizininde tutabilir ve gerekirse `.claude/skills` veya `.cursor/skills` için sembolik bağ (symlink) oluşturabilirsiniz.

### Standart Bir Skill Klasörü Nasıl Görünür?

```text
.agents/
├── rules/
│   └── project-standards.md        # Her oturumda geçerli kısa proje kuralları
└── skills/
    └── postgres-best-practices/
        ├── SKILL.md                # YAML frontmatter (name, description) + ana talimatlar
        ├── references/             # Yalnızca gerektiğinde okunan derin dokümanlar
        └── scripts/                # Opsiyonel doğrulama veya yardımcı betikler
```

---

## ⚡ 2. CLI ile Hızlı Kurulum Yöntemleri

### A) `antigravity-awesome-skills` CLI ile Kurulum
`sickn33/antigravity-awesome-skills` paketinden etkileşimli veya seçici kurulum yapmak için:

```bash
# İnteraktif kurulum sihirbazını başlatır (araç ve kategori seçimi)
npx antigravity-awesome-skills

# Belirli bir hedef araç için kurulum (örnek)
npx antigravity-awesome-skills --target antigravity
```

### B) Vercel Labs `npx skills` Paket Yöneticisi (Önerilen)
GitHub üzerindeki herhangi bir `SKILL.md` uyumlu repodan yalnızca ihtiyacınız olan tek bir skill'i indirmek için:

```bash
# Kayıt defterinde skill arama
npx skills find postgres

# Belirli bir repodan yalnızca tek bir skill ekleme
npx skills add anthropics/skills --skill frontend-design
npx skills add vercel-labs/agent-skills --skill react-best-practices
npx skills add supabase/agent-skills

# Kurulumu global olarak yapmak için (-g / --global)
npx skills add obra/superpowers --skill systematic-debugging --global
```

### C) Manuel (Seçici) Git Kopyalama
Ek bir CLI aracı kullanmadan yalnızca istediğiniz skill klasörünü projenize almak için:

```bash
# 1. Repoyu geçici bir klasöre sığ (shallow) klonlayın
git clone --depth 1 https://github.com/anthropics/skills.git /tmp/anthropic-skills

# 2. Yalnızca ihtiyacınız olan skill klasörünü projenize kopyalayın
mkdir -p .agents/skills
cp -R /tmp/anthropic-skills/skills/frontend-design .agents/skills/

# 3. Geçici klasörü temizleyin
rm -rf /tmp/anthropic-skills
```

### D) MCP Sunucusu Ekleme (Örnek: Context7 & Playwright)
Harici araçlar (MCP) genellikle ilgili aracın `mcp_config.json` veya `.mcp.json` dosyasına eklenir:

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    },
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    }
  }
}
```

---

## 🧠 3. Bağlam Kirliliğini (Context Bloat) Önleme Stratejisi

Yeni başlayanların en sık yaptığı hata, yüzlerce skill içeren dev paketlerin **tamamını tek seferde global klasöre yüklemektir**. Bu yaklaşım ciddi kalite düşüşüne yol açar:

1. **Sistem Prompt Şişmesi:** Agent her oturum başında yüklü tüm skill'lerin başlık ve tetikleme açıklamalarını bağlam penceresine (context window) alır. 100+ skill, daha tek satır kod yazmadan binlerce token tüketir.
2. **Çakışan Kurallar:** Bir skill "her zaman REST + Express kullan" derken diğeri "NestJS + GraphQL" önerebilir; model kararsızlaşır ve halüsinasyon artar.
3. **Yanlış Tetiklenme (False Triggering):** İlgisiz skill'ler benzer anahtar kelimeler nedeniyle devreye girerek modelin dikkatini dağıtır.

### Altın Kurallar (Best Practices)

- **Proje Bazlı Dar Setler Kullanın (3–7 Skill Kuralı):**
  Her projede yalnızca o projenin teknoloji yığınına uyan **3 ila 7 aktif skill** bulundurun.
  - *Örnek Full-Stack Web Projesi:* `react-best-practices` + `prisma/skills` + `security-review` + `tdd-workflow`.
  - *Örnek C++ Sistem Projesi:* `cpp-memory-safety` + `systematic-debugging` + `serena` (LSP MCP).
- **Global vs. Proje Ayrımı Yapın:**
  - **Global klasöre** yalnızca her projede geçerli olan dil-bağımsız çekirdek disiplinleri koyun (`systematic-debugging`, `verification-loop`, `security-review`).
  - **Proje klasörüne (`.agents/skills/`, `.claude/skills/`, `.cursor/rules/`)** framework'e özgü skill'leri koyun ve Git ile ekip arkadaşlarınızla paylaşın.
- **Kademeli Açıklama (Progressive Disclosure) Tercih Edin:**
  `SKILL.md` dosyasını kısa ve öz tutun (~150–300 satır). Uzun API tablolarını veya örnek şablonları aynı klasördeki `references/` altına koyun; agent bunları yalnızca gerçekten ihtiyaç duyduğunda okusun.
- **Stratejik Bağlam Sıkıştırma (Strategic Compaction):**
  Araştırma → Planlama → Uygulama aşamaları arasında bağlamı bilinçli olarak sıkıştırın (`/compact` veya `strategic-compact`), böylece eski arama çıktıları uygulama kalitesini düşürmez.
- **Üçüncü Parti Skill'leri Denetleyin:**
  Topluluktan bir skill kurmadan önce içindeki `SKILL.md` ve varsa `scripts/` dosyalarını mutlaka okuyun. Bilinmeyen URL'lere `curl | bash` çalıştıran veya `~/.ssh` / `.env` gibi hassas dizinlere erişim isteyen skill'leri **asla** kurmayın.
